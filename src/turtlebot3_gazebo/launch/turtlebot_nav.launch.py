"""
TurtleBot3 导航启动文件
同时启动 Gazebo 仿真、SLAM 定位、Nav2 导航栈和 RViz

功能：在 RViz 中点击 "Navigation2 Goal" 设置目标点，自动规划路径
"""
import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node


def generate_launch_description():
    # 获取官方包的共享目录
    turtlebot3_gazebo_share = get_package_share_directory('turtlebot3_gazebo')
    turtlebot3_bringup_share = get_package_share_directory('turtlebot3_bringup')
    turtlebot3_nav_share = get_package_share_directory('turtlebot3_navigation2')
    slam_toolbox_share = get_package_share_directory('slam_toolbox')
    
    # 启动 Gazebo 仿真环境
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_gazebo_share, 'launch', 'turtlebot3_world.launch.py')
        )
    )
    
    # 启动 SLAM Toolbox（用于定位，而非建图）
    # 使用在线同步定位模式
    slam_node = Node(
        package='slam_toolbox',
        executable='sync_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            os.path.join(slam_toolbox_share, 'config', 'mapper_params_online_sync.yaml'),
            {'use_sim_time': True}
        ]
    )
    
    # 启动 Nav2 导航栈
    nav2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_nav_share, 'launch', 'navigation2.launch.py')
        )
    )
    
    # 启动 RViz2（配置了导航目标点设置功能）
    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_bringup_share, 'launch', 'rviz2.launch.py')
        )
    )
    
    return LaunchDescription([gazebo, slam_node, nav2, rviz])
