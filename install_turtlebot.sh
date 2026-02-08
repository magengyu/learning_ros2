#!/bin/bash

echo "开始安装TurtleBot3相关包..."

# 更新软件包列表
sudo apt-get update

# 安装turtlebot3相关包
sudo apt-get install -y \
    ros-humble-turtlebot3 \
    ros-humble-turtlebot3-simulations \
    ros-humble-turtlebot3-gazebo \
    ros-humble-turtlebot3-bringup \
    ros-humble-turtlebot3-msgs \
    ros-humble-turtlebot3-navigation2 \
    ros-humble-turtlebot3-slam \
    gazebo11 \
    libgazebo11-dev

# 设置环境变量
echo "export TURTLEBOT3_MODEL=burger" >> ~/.bashrc
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc

# 创建工作空间
mkdir -p ~/turtlebot3_ws/src
cd ~/turtlebot3_ws

# 从源码安装turtlebot3_gazebo
cd ~/turtlebot3_ws/src
if [ ! -d "turtlebot3_simulations" ]; then
    git clone -b humble https://github.com/ROBOTIS-GIT/turtlebot3_simulations.git
fi

# 构建工作空间
cd ~/turtlebot3_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install

echo "安装完成！"
echo "请运行: source ~/.bashrc"
