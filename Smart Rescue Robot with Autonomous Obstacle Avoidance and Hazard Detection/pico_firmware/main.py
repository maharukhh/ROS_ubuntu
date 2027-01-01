# Smart Rescue Robot - Raspberry Pi Pico (RP2040) MicroPython firmware
# Pin assignments transcribed from the project report:
# L298N IN1..IN4: GP6, GP7, GP8, GP9
# HC-SR04 TRIG: GP3; ECHO: GP2 through 1k/2k voltage divider
# SG90 signal: GP15; IR flame sensor DO: GP16
#
# Serial protocol:
#   Pico -> host: DATA,front_cm,fire(0/1),left_cm,right_cm
#   Host -> Pico: M,F | M,B | M,L | M,R | M,S
#                  A,angle_degrees
#
# IMPORTANT: HC-SR04 ECHO is 5V on many modules. Use a resistor divider
# to reduce it to a Pico-safe ~3.3V. Share grounds. Do not power motors
# from Pico GPIO pins. Check your exact module's voltage requirements.

from machine import Pin, PWM, time_pulse_us
import sys
import time

# Motor driver direction pins
IN1 = Pin(6, Pin.OUT)
IN2 = Pin(7, Pin.OUT)
IN3 = Pin(8, Pin.OUT)
IN4 = Pin(9, Pin.OUT)

TRIG = Pin(3, Pin.OUT)
ECHO = Pin(2, Pin.IN)
FLAME = Pin(16, Pin.IN)
SERVO = PWM(Pin(15))
SERVO.freq(50)

# Flame sensor in the report is active LOW.
FLAME_ACTIVE_LOW = True
SERVO_CENTER = 90
last_host_message = time.ticks_ms()


def set_servo(angle):
    angle = max(0, min(180, int(angle)))
    # Approximate SG90 pulse range: 0.5ms to 2.5ms at 50Hz.
    pulse_us = 500 + (angle / 180.0) * 2000
    SERVO.duty_u16(int(pulse_us * 65535 / 20000))


def motors_stop():
    IN1.value(0); IN2.value(0); IN3.value(0); IN4.value(0)


def move(command):
    # Differential drive; adjust motor polarity if the physical wiring differs.
    if command == "F":
        IN1.value(1); IN2.value(0); IN3.value(1); IN4.value(0)
    elif command == "B":
        IN1.value(0); IN2.value(1); IN3.value(0); IN4.value(1)
    elif command == "L":
        IN1.value(0); IN2.value(1); IN3.value(1); IN4.value(0)
    elif command == "R":
        IN1.value(1); IN2.value(0); IN3.value(0); IN4.value(1)
    else:
        motors_stop()


def distance_cm():
    TRIG.value(0)
    time.sleep_us(3)
    TRIG.value(1)
    time.sleep_us(10)
    TRIG.value(0)
    try:
        duration = time_pulse_us(ECHO, 1, 30000)
        if duration < 0:
            return -1.0
        return (duration * 0.0343) / 2
    except OSError:
        return -1.0


def flame_detected():
    raw = FLAME.value()
    return (raw == 0) if FLAME_ACTIVE_LOW else (raw == 1)


def read_command():
    try:
        if sys.stdin in __import__("select").select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.readline().strip()
    except Exception:
        pass
    return None


def main():
    global last_host_message
    motors_stop()
    set_servo(SERVO_CENTER)
    left_cm = -1.0
    right_cm = -1.0
    last_scan = time.ticks_ms()
    last_report = time.ticks_ms()

    while True:
        line = read_command()
        if line:
            parts = line.split(",")
            if len(parts) == 2 and parts[0] == "M":
                last_host_message = time.ticks_ms()
                move(parts[1].strip().upper())
            elif len(parts) == 2 and parts[0] == "A":
                last_host_message = time.ticks_ms()
                try:
                    set_servo(int(parts[1]))
                    time.sleep_ms(250)
                    reading = distance_cm()
                    if int(parts[1]) >= 90:
                        left_cm = reading
                    else:
                        right_cm = reading
                    set_servo(SERVO_CENTER)
                except ValueError:
                    pass

        # Fail-safe: stop if the USB/ROS host stops sending commands.
        if time.ticks_diff(time.ticks_ms(), last_host_message) > 1000:
            motors_stop()

        now = time.ticks_ms()
        if time.ticks_diff(now, last_report) >= 150:
            front = distance_cm()
            fire = 1 if flame_detected() else 0
            print("DATA,{:.1f},{},{:.1f},{:.1f}".format(
                front, fire, left_cm, right_cm))
            last_report = now
        time.sleep_ms(20)


main()
