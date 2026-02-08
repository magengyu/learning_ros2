"""
TurtleBot3 World 启动文件
============================
该启动文件用于在Gazebo仿真器中启动TurtleBot3世界环境。

功能：
- 初始化Gazebo仿真器
- 加载TurtleBot3世界环境
"""

import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    """
    生成TurtleBot3世界仿真的启动描述。
    
    返回值:
        LaunchDescription: 包含Gazebo启动配置和TurtleBot3世界环境
    """
    # 获取所需包的share目录
    gazebo_share = get_package_share_directory('gazebo_ros')
    turtlebot_share = get_package_share_directory('turtlebot3_gazebo')
    
    # 配置Gazebo启动和TurtleBot3世界环境
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            # 默认Gazebo启动文件的路径
            os.path.join(gazebo_share, 'launch', 'gazebo.launch.py')
        ),
        # 指定要在Gazebo中加载的世界文件
        launch_arguments={
            'world': os.path.join(turtlebot_share, 'worlds', 'turtlebot3_world.world')
        }.items()
    )
    
    # 返回包含配置好Gazebo环境的启动描述
    return LaunchDescription([gazebo])
