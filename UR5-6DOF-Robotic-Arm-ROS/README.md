# UR5 6-DOF Robotic Arm – ROS Simulation

A robotics project focused on modeling, visualization, and simulation of the **Universal Robots UR5 6-DOF robotic arm** using Robot Operating System (ROS Noetic) and Ubuntu.

This project explores the development of a digital representation of a six-degree-of-freedom robotic manipulator, focusing on its structure, joint movements, kinematics, coordinate frames, and simulation environment.

## Overview

Industrial robotic arms such as the UR5 are widely used in manufacturing, assembly, material handling, and automation.

Simulation provides a safe and cost-effective way to understand robotic systems before working with physical hardware.

This project focuses on developing a UR5 robotic arm simulation using ROS tools and robot description files.

The project covers the following areas:

- Robot modeling using URDF and Xacro.
- Six revolute joints representing the UR5 structure.
- Visual and collision geometry.
- Joint state publishing and monitoring.
- Robot state publishing and TF transformations.
- 3D robot visualization using RViz.
- Interactive joint movement and control.

**Note:** Features are documented according to their implementation and testing status. Some features are planned for future development.

## Features

- UR5 six-degree-of-freedom robotic arm model.
- Robot links and joint configuration.
- Joint position and movement visualization.
- URDF-based robot description.
- Robot coordinate frames and TF tree.
- RViz-based 3D visualization.
- Interactive joint control.
- ROS-based simulation architecture.

## Robot Specifications

| Parameter | Description |
|---|---|
| Robot | Universal Robots UR5 |
| Robot Type | Industrial Manipulator |
| Degrees of Freedom | 6 |
| Joint Type | Revolute |
| Middleware | ROS Noetic |
| Operating System | Ubuntu 20.04 LTS |
| Description Format | URDF / Xacro |
| Visualization | RViz |
| Build System | Catkin |

## UR5 Joint Configuration

The UR5 robotic arm consists of six revolute joints.

| No. | Joint Name | Movement |
|---|---|---|
| 1 | Shoulder Pan | Base rotation |
| 2 | Shoulder Lift | Shoulder movement |
| 3 | Elbow | Elbow movement |
| 4 | Wrist 1 | Wrist rotation |
| 5 | Wrist 2 | Wrist movement |
| 6 | Wrist 3 | End wrist rotation |

## System Architecture

The ROS-based system uses different components to describe, control, and visualize the robotic arm.

| Component | Purpose |
|---|---|
| URDF / Xacro | Defines robot links and joints |
| robot_state_publisher | Publishes robot transformations |
| joint_state_publisher | Publishes joint positions |
| RViz | Displays the robot in 3D |
| TF | Manages coordinate transformations |
| Catkin | Builds the ROS workspace |

## Project Structure

```text
UR5-6DOF-Robotic-Arm-ROS/
│
├── launch/
│   └── ur5_rviz.launch
│
├── meshes/
│   ├── base.dae
│   ├── shoulder.dae
│   ├── upperarm.dae
│   ├── forearm.dae
│   ├── wrist1.dae
│   ├── wrist2.dae
│   └── wrist3.dae
│
├── rviz/
│   └── UR5 RViz configuration
│
├── screenshots/
│   ├── Arm-Visualization.PNG
│   ├── Capture.PNG
│   └── Global Display Settings.PNG
│
├── urdf/
│   └── UR5 robot description
│
├── CMakeLists.txt
├── package.xml
└── README.md
```

## Prerequisites

Before running the project, the following software is required:

| Requirement | Version |
|---|---|
| Operating System | Ubuntu 20.04 LTS |
| ROS | Noetic Ninjemys |
| Build Tool | Catkin |
| Python | Python 3 |
| Visualization | RViz |

### Install Required ROS Packages

```bash
sudo apt update

sudo apt install ros-noetic-xacro \
ros-noetic-robot-state-publisher \
ros-noetic-joint-state-publisher \
ros-noetic-joint-state-publisher-gui \
ros-noetic-rviz \
ros-noetic-tf
```

## Installation

### 1. Clone the Repository

```bash
cd ~/catkin_d/src

git clone https://github.com/maharukhh/ROS_ubuntu.git
```

### 2. Navigate to the Project

```bash
cd ~/catkin_d/src/ROS_ubuntu/UR5-6DOF-Robotic-Arm-ROS
```

### 3. Build the ROS Workspace

```bash
cd ~/catkin_d
catkin_make
```

### 4. Source the Workspace

```bash
source ~/catkin_d/devel/setup.bash
```

**Note:** The package must be configured correctly in the Catkin workspace before building. The project folder must be placed or linked inside the workspace's `src` directory.

## Usage

The following commands illustrate the intended ROS visualization workflow. They should be used after verifying the package configuration and launch file.

### 1. Start ROS Master

```bash
roscore
```

### 2. Launch the Robot Visualization

Open another terminal:

```bash
source ~/catkin_d/devel/setup.bash

roslaunch ur5_6dof_description ur5_rviz.launch
```

### 3. Visualize the Robot

Once configured, RViz displays the UR5 robotic arm, its links, joints, and coordinate frames.

### 4. Interactive Joint Control

The joint state publisher GUI can be used to change individual joint positions and observe the corresponding robot movement in RViz.

## Validation and Testing

The robot model can be validated using the following tools after configuring the relevant files and ROS nodes.

### Check URDF Structure

```bash
check_urdf ur5.urdf
```

### Monitor Joint States

```bash
rostopic echo /joint_states
```

### Inspect TF Transformations

```bash
rosrun tf tf_echo world ee_link
```

## Screenshots and Demonstrations

The following screenshots show the UR5 robotic arm model and its visualization environment.

### 1. UR5 Robotic Arm Visualization

![UR5 Arm Visualization](screenshots/Arm%20Visualization.PNG)

### 2. Robot Model in RViz

![Robot Model in RViz](screenshots/Capture.PNG)

### 3. RViz Global Display Settings

![RViz Global Display Settings](screenshots/Global%20Display%20Settings.PNG)

## Learning Objectives

Through this project, I aim to:

- Understand the architecture of a six-degree-of-freedom robotic manipulator.
- Learn robot modeling using URDF and Xacro.
- Develop practical experience with ROS Noetic.
- Understand forward and inverse kinematics.
- Explore coordinate transformations and TF frames.
- Work with robot visualization using RViz.
- Develop skills in robotic simulation and motion planning.

## Future Improvements

The following features are planned for future development:

- [ ] Complete UR5 robot description using URDF/Xacro.
- [ ] Add realistic visual and collision meshes.
- [ ] Configure interactive joint control.
- [ ] Add TF tree visualization.
- [ ] Integrate Gazebo for physics-based simulation.
- [ ] Integrate MoveIt for motion planning.
- [ ] Implement forward and inverse kinematics.
- [ ] Add an end-effector or robotic gripper.
- [ ] Develop pick-and-place applications.
- [ ] Explore trajectory planning and robot control.

## Technologies Used

- Ubuntu 20.04 LTS
- ROS Noetic
- Python
- URDF / Xacro
- RViz
- Gazebo (planned)
- MoveIt (planned)
- Git and GitHub

## Author

**Mahrukh Owais**

Robotics and Intelligent Systems Student  
Bahria University

Interested in Robotics, Artificial Intelligence, Machine Learning, Natural Language Processing, Computer Vision, Automation, and Intelligent Systems.

- GitHub: [@maharukhh](https://github.com/maharukhh)
- Repository: [ROS_ubuntu](https://github.com/maharukhh/ROS_ubuntu)

## License

This project is intended for educational and research purposes.

Original project code is licensed under the MIT License. Third-party robot models and mesh assets retain their respective original licenses and attribution requirements.

---

**More robotics experiments, implementations, and updates coming soon!**

If you find this project interesting, feel free to explore the repository and follow my robotics development journey.
