from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    model_path = os.path.join(
        get_package_share_directory('turtlebot3_simulations'),
        'turtlebot3_gazebo/models'
    )
    
    gazebo_env = SetEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH', model_path
    )
    
    world_file = os.path.join(
        get_package_share_directory('turtlebot3_simulations'),
        'turtlebot3_gazebo/worlds/turtlebot3_world.sdf'
    )
    
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            get_package_share_directory('ros_gz_sim'),
            '/launch/gz_sim.launch.py'
        ]),
        launch_arguments={
            'gz_args': '-s ' + world_file
        }.items(),
    )
    
    return LaunchDescription([
        gazebo_env,
        gazebo,
    ])
