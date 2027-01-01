#!/usr/bin/env python3
"""ROS Noetic bridge/controller for the Smart Rescue Robot.

Serial protocol expected from pico_firmware/main.py:
  Pico -> ROS: DATA,<front_cm>,<fire>,<left_cm>,<right_cm>
  ROS -> Pico: M,<F|B|L|R|S>   (movement / stop)
              A,<angle_degrees> (servo scan)

The report documents the hardware and behavior, but does not include the
complete original source files. This is a clean, documented implementation
based on the report's pin map, thresholds and screenshots.
"""
import threading
import time

import rospy
import serial
from std_msgs.msg import Bool, Float32, String


class PicoBridge:
    def __init__(self, port, baud):
        self.ser = serial.Serial(port, baud, timeout=0.2)
        self.lock = threading.Lock()
        self.latest = None
        self.alive = True
        self.reader = threading.Thread(target=self._read_loop, daemon=True)
        self.reader.start()

    def _read_loop(self):
        while self.alive and not rospy.is_shutdown():
            try:
                line = self.ser.readline().decode("utf-8", "ignore").strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) == 5 and parts[0] == "DATA":
                    try:
                        packet = (float(parts[1]), parts[2] == "1",
                                  float(parts[3]), float(parts[4]))
                        with self.lock:
                            self.latest = (time.monotonic(), packet)
                    except ValueError:
                        rospy.logwarn_throttle(5.0, "Invalid Pico sensor packet: %s", line)
            except (serial.SerialException, OSError) as exc:
                rospy.logerr("Pico serial read failed: %s", exc)
                self.alive = False
                break

    def get(self):
        with self.lock:
            return self.latest

    def send(self, command):
        try:
            with self.lock:
                self.ser.write(("M,%s\n" % command).encode())
        except (serial.SerialException, OSError) as exc:
            rospy.logerr("Pico serial write failed: %s", exc)

    def scan(self, angle):
        try:
            with self.lock:
                self.ser.write(("A,%d\n" % int(angle)).encode())
        except (serial.SerialException, OSError) as exc:
            rospy.logerr("Pico servo command failed: %s", exc)

    def close(self):
        self.alive = False
        try:
            self.send("S")
            self.ser.close()
        except Exception:
            pass


class RobotGuard:
    def __init__(self):
        rospy.init_node("robot_guard")
        port = rospy.get_param("~port", "/dev/ttyACM0")
        baud = int(rospy.get_param("~baud", 115200))
        self.stop_cm = float(rospy.get_param("~stop_distance_cm", 25.0))
        self.turn_time = float(rospy.get_param("~turn_time_sec", 0.6))
        self.back_time = float(rospy.get_param("~back_time_sec", 0.4))
        self.left_angle = int(rospy.get_param("~servo_left_angle", 150))
        self.right_angle = int(rospy.get_param("~servo_right_angle", 30))
        self.center_angle = int(rospy.get_param("~servo_center_angle", 90))
        self.enabled = bool(rospy.get_param("~start_enabled", True))
        self.state = "STARTING"
        self.bridge = PicoBridge(port, baud)
        self.dist_pub = rospy.Publisher("/obstacle_distance", Float32, queue_size=10)
        self.fire_pub = rospy.Publisher("/fire_detected", Bool, queue_size=10)
        self.state_pub = rospy.Publisher("/robot_state", String, queue_size=10)
        self.last_command = None
        self.fire_hits = 0
        rospy.on_shutdown(self.shutdown)
        rospy.loginfo("Connected to Pico on %s at %d baud", port, baud)

    def set_state(self, state):
        if state != self.state:
            self.state = state
            rospy.loginfo("State: %s", state)
        self.state_pub.publish(String(data=state))

    def command(self, value):
        if value != self.last_command:
            self.bridge.send(value)
            self.last_command = value

    def stop(self):
        self.command("S")

    def timed_move(self, cmd, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not rospy.is_shutdown():
            self.command(cmd)
            rospy.sleep(0.05)
        self.stop()

    def look(self, angle):
        self.bridge.scan(angle)
        rospy.sleep(0.7)
        packet = self.bridge.get()
        if packet is None:
            return -1.0
        _, (_, _, left_cm, right_cm) = packet
        # Firmware reports the most recent side readings; caller chooses one.
        return left_cm if angle == self.left_angle else right_cm

    def avoid(self):
        self.set_state("AVOIDING")
        self.stop()
        left = self.look(self.left_angle)
        right = self.look(self.right_angle)
        rospy.loginfo("Scan -> left: %.1f cm, right: %.1f cm", left, right)
        self.bridge.scan(self.center_angle)
        if left < 0 or right < 0 or (left <= self.stop_cm and right <= self.stop_cm):
            self.set_state("BLOCKED")
            self.timed_move("B", self.back_time)
            self.timed_move("R", self.turn_time)
        elif left > right:
            self.timed_move("L", self.turn_time)
        else:
            self.timed_move("R", self.turn_time)

    def run(self):
        rate = rospy.Rate(10)
        while not rospy.is_shutdown():
            packet = self.bridge.get()
            if packet is None or time.monotonic() - packet[0] > 1.0:
                self.stop()
                self.set_state("NO_SENSOR_DATA")
                rate.sleep()
                continue
            _, (distance, fire, left, right) = packet
            self.dist_pub.publish(Float32(data=distance))
            self.fire_hits = min(self.fire_hits + 1, 5) if fire else max(self.fire_hits - 1, 0)
            fire_confirmed = self.fire_hits >= 3
            self.fire_pub.publish(Bool(data=fire_confirmed))

            if fire_confirmed:
                self.stop()
                self.set_state("FIRE_DETECTED")
            elif not self.enabled:
                self.stop()
                self.set_state("DISABLED")
            elif distance < 0:
                self.stop()
                self.set_state("NO_SENSOR_DATA")
            elif distance <= self.stop_cm:
                self.avoid()
            else:
                self.command("F")
                self.set_state("FORWARD")
            rate.sleep()

    def shutdown(self):
        self.stop()
        self.bridge.close()


if __name__ == "__main__":
    RobotGuard().run()
