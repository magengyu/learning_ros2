"""
TurtleBot3 SLAM 建图启动文件
同时启动 Gazebo 仿真、RViz 可视化和 SLAM 建图（使用 slam_toolbox）
"""
import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node


def generate_launch_description():
    turtlebot3_gazebo_share = get_package_share_directory('turtlebot3_gazebo')
    turtlebot3_bringup_share = get_package_share_directory('turtlebot3_bringup')
    slam_toolbox_share = get_package_share_directory('slam_toolbox')
    
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_gazebo_share, 'launch', 'turtlebot3_world.launch.py')
        )
    )
    
    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(turtlebot3_bringup_share, 'launch', 'rviz2.launch.py')
        )
    )
    
    slam_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            os.path.join(slam_toolbox_share, 'config', 'mapper_params_online_async.yaml'),
            {'use_sim_time': True}
        ]
    )
    
    return LaunchDescription([gazebo, rviz, slam_node])
