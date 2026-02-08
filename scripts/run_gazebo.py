#!/usr/bin/env python3

import subprocess
import sys
import os


def launch_gazebo_with_turtlebot3():
    env = os.environ.copy()
    
    model_path = os.path.join(
        os.path.expanduser('~'),
        'turtlebot3_ws/src/turtlebot3/turtlebot3_simulations/turtlebot3_gazebo/models'
    )
    env['GZ_SIM_RESOURCE_PATH'] = model_path
    
    world_file = os.path.join(
        os.path.expanduser('~'),
        'turtlebot3_ws/src/turtlebot3/turtlebot3_simulations/turtlebot3_gazebo/worlds/turtlebot3_world.sdf'
    )
    
    if not os.path.exists(world_file):
        print(f'World file not found: {world_file}')
        world_file = 'empty.sdf'
    
    gz_cmd = [
        'ros2', 'launch', 'ros_gz_sim', 'gz_sim.launch.py',
        'gz_args:= -s ' + world_file
    ]
    
    print('='*50)
    print('Starting Gazebo Simulation with TurtleBot3')
    print('='*50)
    print(f'World: {world_file}')
    print(f'Model path: {model_path}')
    print()
    print('Commands to control TurtleBot3:')
    print('  Keyboard control: ros2 run turtlebot3_teleop teleop_twist_keyboard')
    print('  RViz: ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py')
    print()
    
    subprocess.run(' '.join(gz_cmd), env=env, shell=True)


if __name__ == '__main__':
    launch_gazebo_with_turtlebot3()
