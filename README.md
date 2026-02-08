# TurtleBot3 Gazebo Simulation

这是一个ROS2和Gazebo集成的turtlebot3机器人仿真项目。

## 依赖

确保你已经安装了以下软件：
- ROS2 Humble
- Gazebo
- turtlebot3相关包

## 安装步骤

1. 安装turtlebot3包：
```bash
sudo apt-get install ros-humble-turtlebot3*
sudo apt-get install ros-humble-gazebo*
```

2. 构建工作空间：
```bash
cd ~/turtlebot3_ws
colcon build --symlink-install
source install/setup.bash
```

## 使用方法

### 启动仿真环境
```bash
cd ~/turtlebot3_ws
source install/setup.bash
ros2 launch turtlebot3_control turtlebot3_control.launch.py
```

### 使用键盘控制
```bash
ros2 run turtlebot3_teleop teleop_keyboard
```

### 运行自动移动脚本
```bash
cd ~/turtlebot3_ws
source install/setup.bash
ros2 run turtlebot3_gazebo turtlebot_mover.py
```

## 项目结构

- `launch/`: 包含launch文件
- `worlds/`: 包含Gazebo世界文件
- `scripts/`: 包含Python脚本
- `models/`: 包含机器人模型
