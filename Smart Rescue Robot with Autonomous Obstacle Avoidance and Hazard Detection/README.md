# Smart Rescue Robot with Autonomous Obstacle Avoidance and Hazard Detection

A low-cost, two-wheel-drive (2WD) educational rescue-robot prototype using a Raspberry Pi Pico (RP2040), ROS Noetic, ultrasonic obstacle sensing, servo-based left/right scanning, and IR flame detection.

## Project overview

The robot is designed to demonstrate basic autonomous movement and hazard response. The Pico reads the sensors and drives the motors; a laptop running Ubuntu 20.04 and ROS Noetic communicates with the Pico over USB serial.

- Moves forward, backward, left, right, and stop.
- Measures front distance with an HC-SR04 ultrasonic sensor.
- Turns the ultrasonic sensor using an SG90 servo to scan left and right when blocked.
- Uses an IR flame sensor; a confirmed fire signal causes an immediate stop.
- Publishes distance, fire state, and robot state as ROS topics.
- Stops the motors if host communication is lost for more than one second (firmware fail-safe).

## Hardware

| Component | Purpose |
|---|---|
| Raspberry Pi Pico / RP2040 | Main controller |
| L298N motor driver | Drives the two DC geared motors |
| 2 × DC geared motors and wheels | Differential-drive motion |
| HC-SR04 ultrasonic sensor | Distance measurement |
| SG90 servo motor | Left/right sensor scan |
| IR flame sensor module | Digital flame indication |
| 7.4 V battery pack | Motor supply |
| Laptop with Ubuntu 20.04 | ROS Noetic host; USB serial link |

## Pin connections

| Pico GPIO | Connection |
|---|---|
| GP6 | L298N IN1 |
| GP7 | L298N IN2 |
| GP8 | L298N IN3 |
| GP9 | L298N IN4 |
| GP3 | HC-SR04 TRIG |
| GP2 | HC-SR04 ECHO through 1 kΩ / 2 kΩ voltage divider |
| GP15 | SG90 servo signal |
| GP16 | Flame sensor DO |

The report specifies common ground for the Pico, motor driver, sensors, servo, and battery system. The L298N motor outputs connect to the two drive motors. Motor power must not be supplied through Pico GPIO pins.

**Electrical safety:** HC-SR04 ECHO may output 5 V; use the stated resistor divider to bring it to approximately 3.3 V before GP2. Use a suitable regulated supply for the servo and sensors, confirm the module voltage requirements, and share ground. Verify wiring before powering the circuit.

## Repository structure

```text
Smart_Rescue_Robot_GitHub/
├── README.md
├── requirements.txt
├── .gitignore
├── pico_firmware/
│   └── main.py
├── ros_workspace/
│   └── src/
│       └── robot_guard/
│           ├── package.xml
│           ├── CMakeLists.txt
│           ├── launch/
│           │   └── robot_guard.launch
│           └── scripts/
│               └── robot_guard.py
└── docs/
    └── images/
        ├── wiring_circuit_diagram.jpg
        ├── system_block_diagram.png
        ├── assembled_robot_front_view.jpg
        ├── assembled_robot_top_view.jpg
        └── ...report screenshots
```

## Circuit and project photographs

### Wiring circuit diagram
![Wiring circuit diagram](docs/images/wiring_circuit_diagram.jpg)

### System block diagram
![System block diagram](docs/images/system_block_diagram.png)

### Assembled robot
| Front / side view | Top view |
|---|---|
| ![Robot front view](docs/images/assembled_robot_front_view.jpg) | ![Robot top view](docs/images/assembled_robot_top_view.jpg) |

## Software requirements

- Ubuntu 20.04
- ROS Noetic
- Python 3
- `rospy`, `std_msgs`
- `pyserial`
- MicroPython firmware on the Raspberry Pi Pico

Install the Python serial dependency on the ROS computer:

```bash
sudo apt update
sudo apt install python3-serial
```

## Setup and run

1. Copy `pico_firmware/main.py` to the Raspberry Pi Pico using Thonny or another MicroPython tool.
2. Check the GPIO wiring and power connections against the table above.
3. Connect the Pico to the Ubuntu laptop by USB.
4. If required, grant your user serial-port access:

```bash
sudo usermod -a -G dialout $USER
```

Log out and log back in after changing the group. Check the actual port:

```bash
ls /dev/ttyACM*
```

5. Create/use a catkin workspace and copy the `robot_guard` package into its `src` directory:

```bash
mkdir -p ~/catkin_ws/src
cp -r ros_workspace/src/robot_guard ~/catkin_ws/src/
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

6. Launch the controller (change the port parameter if your Pico uses another device):

```bash
roslaunch robot_guard robot_guard.launch
```

## ROS topics

| Topic | Type | Meaning |
|---|---|---|
| `/obstacle_distance` | `std_msgs/Float32` | Current front distance in cm |
| `/fire_detected` | `std_msgs/Bool` | Confirmed fire state |
| `/robot_state` | `std_msgs/String` | Current controller state |

Monitor topics:

```bash
rostopic echo /obstacle_distance
rostopic echo /fire_detected
rostopic echo /robot_state
```

## Behavior / decision logic

1. Read front distance and flame sensor state.
2. Send sensor information to the ROS host over USB serial.
3. If fire is confirmed, stop both motors and publish `FIRE_DETECTED`.
4. If front distance is above the 25 cm threshold, move forward.
5. If the path is blocked, scan left and right at the configured servo angles.
6. Turn toward the clearer side. If both sides are blocked or a scan is unavailable, reverse and turn.
7. Repeat the sensing and decision cycle.

The launch configuration uses the values: 115200 baud, 25 cm obstacle threshold, 0.6 s turning time, 0.4 s reverse time, and servo scan angles of 150° and 30° (center 90°).

## Serial protocol used by the reconstructed code

The Pico sends:

```text
DATA,<front_cm>,<fire_0_or_1>,<left_cm>,<right_cm>
```

ROS sends:

```text
M,F
M,B
M,L
M,R
M,S
A,150
A,30
A,90
```

Both files must use the same protocol. The protocol is documented here because the report screenshots do not expose every line of the original Pico firmware.

## Results reported

The project report records successful ROS package build and launch, serial communication with the Pico, movement states such as `FORWARD` and `AVOIDING`, obstacle-distance readings around 55–56 cm in the shown sample, and a fire-detection event in the runtime log. It also notes that the sample distance values were not independently checked against a ruler, so they should not be treated as a formal accuracy result.

## Limitations and future improvements

- Calibrate motor direction, servo angles, sensor thresholds, and flame-sensor polarity on the actual hardware.
- Perform repeatable distance tests against a ruler and obstacle tests at multiple positions.
- Add wireless communication, camera feedback, smoke/gas and temperature sensing, wheel encoders, and an emergency-stop button.
- This is an educational prototype, not professional rescue or fire-safety equipment.

## References

- [Raspberry Pi Pico / RP2040 documentation](https://www.raspberrypi.com/documentation/microcontrollers/)
- [ROS Noetic documentation](https://docs.ros.org/en/noetic/)
- [rospy wiki](http://wiki.ros.org/rospy)
- [L298 datasheet](https://www.st.com/resource/en/datasheet/l298.pdf)
- [HC-SR04 module reference](https://www.elecfreaks.com/learn-en/microbitKit/For%20microbit/HC-SR04.html)

Robotic System & Programming Lab — Bahria University.
