# UR5 6-DOF Robotic Arm – ROS Simulation

A robotics project focused on modeling, visualization, and simulation of the **Universal Robots UR5 6-DOF robotic arm** using Robot Operating System (ROS Noetic) and Ubuntu.

The project aims to develop a digital representation of a six-degree-of-freedom robotic manipulator and explore its structure, joint movements, kinematics, coordinate frames, and simulation environment.

## Overview

Industrial robotic arms such as the UR5 are widely used in manufacturing, assembly, material handling, and automation.

Simulation provides a safe and cost-effective way to understand robotic systems before working with physical hardware.

This project explores the development of a UR5 robotic arm simulation using ROS tools and robot description files.

The planned system includes:

- Robot modeling using URDF and Xacro.
- Six revolute joints representing the UR5 structure.
- Visual and collision geometry.
- Joint state publishing and monitoring.
- Robot state publishing and TF transformations.
- 3D robot visualization using RViz.
- Interactive joint movement and control.

**Note:** Features will be documented as they are implemented and tested.

## Features

The project is being developed with the following objectives:

- UR5 six-degree-of-freedom robotic arm model.
- Robot links and joint configuration.
- Joint position and movement visualization.
- URDF/Xacro-based robot description.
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
| URDF/Xacro | Defines robot links and joints |
| robot_state_publisher | Publishes robot transformations |
| joint_state_publisher | Publishes joint positions |
| RViz | Displays the robot in 3D |
| TF | Manages coordinate transformations |
| Catkin | Builds the ROS workspace |

## Project Structure

```text
UR5-6DOF-Robotic-Arm-ROS/
│
├── README.md
│
├── ur5_6dof_description/
│   ├── urdf/
│   ├── meshes/
│   ├── launch/
│   ├── rviz/
│   ├── Screenshots/
│   ├── CMakeLists.txt
│   └── package.xml
│
├── ur5_6dof_gazebo/
│
└── ur5_6dof_moveit/
```

*The structure represents the planned organization. Additional packages and folders will be added as development progresses.*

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

### 1. Open the ROS Workspace

```bash
cd ~/catkin_d/src
```

### 2. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ROS_ubuntu.git
```

### 3. Build the Workspace

```bash
cd ~/catkin_d
catkin_make
```

### 4. Source the Workspace

```bash
source ~/catkin_d/devel/setup.bash
```

**Note:** Replace `YOUR-USERNAME` with your actual GitHub username.

## Usage

The following commands illustrate the intended ROS visualization workflow once the description package and launch file are implemented.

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

Once configured, RViz will display the UR5 robotic arm, its links, joints, and coordinate frames.

### 4. Interactive Joint Control

The joint state publisher GUI can be used to change the position of individual joints and observe the corresponding robot movement in RViz.

## Validation and Testing

The robot model can be validated using the following tools:

**Check URDF Structure**

```bash
check_urdf ur5.urdf
```

**Monitor Joint States**

```bash
rostopic echo /joint_states
```

**Inspect TF Transformations**

```bash
rosrun tf tf_echo world ee_link
```

These commands should be used after the relevant model, nodes, and frames have been configured.

## Screenshots and Demonstrations

Screenshots and demonstrations of the project will be added here as development progresses.

Planned documentation:

- UR5 robotic arm in RViz.
- Joint State Publisher GUI.
- Robot link and joint visualization.
- TF tree diagram.
- Simulation results.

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
- [ ] Add end-effector or robotic gripper.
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

Interested in Robotics, Artificial Intelligence, Machine Learning, Computer Vision, Automation, and Intelligent Systems.

## License

This project is intended for educational and research purposes.

Original project code is licensed under the MIT License. Third-party robot models and mesh assets retain their respective original licenses and attribution requirements.

---

**More robotics experiments, implementations, and updates coming soon!**
