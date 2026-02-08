#!/usr/bin/env python3

import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    gazebo_env = SetEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH',
        os.path.join(get_package_share_directory('turtlebot3_simulations'), 'turtlebot3_gazebo', 'models')
    )

    world_file = os.path.join(
        get_package_share_directory('turtlebot3_simulations'),
        'turtlebot3_gazebo', 'worlds', 'turtlebot3_world.sdf'
    )

    gz_server = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            get_package_share_directory('ros_gz_sim'),
            '/launch/gz_server.launch.py'
        ]),
        launch_arguments={
            'world_sdf_file': world_file,
            'gz_args': '-r'
        }.items(),
    )

    gz_gui = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            get_package_share_directory('ros_gz_sim'),
            '/launch/gz_sim.launch.py'
        ]),
        launch_arguments={
            'gz_args': '-s'
        }.items(),
    )

    return LaunchDescription([
        gazebo_env,
        gz_server,
        gz_gui,
    ])
