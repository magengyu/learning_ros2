"""
TurtleBot3 RViz 启动文件
同时启动 Gazebo 仿真环境和 RViz 可视化界面
"""
import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # 获取官方 turtlebot3_gazebo 包的共享目录路径
    # share 目录包含 launch 文件、配置文件、模型等资源
    turtlebot3_gazebo_share = get_package_share_directory('turtlebot3_gazebo')
    
    # 获取官方 turtlebot3_bringup 包的共享目录路径
    # bringup 包包含机器人启动相关的 launch 文件和配置
    turtlebot3_bringup_share = get_package_share_directory('turtlebot3_bringup')
    
    # 启动 Gazebo 仿真环境
    # 包含机器人模型、传感器插件、物理世界等
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_gazebo_share, 'launch', 'turtlebot3_world.launch.py')
        )
    )
    
    # 启动 RViz2 可视化界面
    # 显示机器人模型、传感器数据、地图等信息
    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_bringup_share, 'launch', 'rviz2.launch.py')
        )
    )
    
    # 同时返回两个启动描述，同时启动 Gazebo 和 RViz
    return LaunchDescription([gazebo, rviz])
