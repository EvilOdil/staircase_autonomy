#!/usr/bin/env python3
"""
Launch file to start DLIO + Staircase Perception + RViz visualization
"""

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    
    # Get package directories
    staircase_pkg = get_package_share_directory('staircase_perception')
    dlio_pkg = FindPackageShare('direct_lidar_inertial_odometry')
    
    # Declare launch arguments
    declare_rviz_arg = DeclareLaunchArgument(
        'rviz',
        default_value='true',
        description='Launch RViz2 for visualization'
    )
    
    declare_launch_marker_publisher_arg = DeclareLaunchArgument(
        'launch_marker_publisher',
        default_value='true',
        description='Whether to launch the marker publisher node.'
    )
    
    # RViz configuration file
    rviz_config_file = os.path.join(staircase_pkg, 'rviz', 'dlio_staircase.rviz')
    
    # Include DLIO launch file
    dlio_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([dlio_pkg, 'launch', 'dlio.launch.py'])
        ]),
        launch_arguments={
            'rviz': 'false',  # We'll launch our own RViz
        }.items()
    )
    
    # Include Staircase Perception launch file
    staircase_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(staircase_pkg, 'launch', 'staircase_robot_nodes.launch.py')
        ]),
        launch_arguments={
            'robot_namespace': '',  # Empty namespace
            'launch_marker_publisher': LaunchConfiguration('launch_marker_publisher'),
        }.items()
    )
    
    # RViz node
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )
    
    return LaunchDescription([
        declare_rviz_arg,
        declare_launch_marker_publisher_arg,
        dlio_launch,
        staircase_launch,
        rviz_node,
    ])
