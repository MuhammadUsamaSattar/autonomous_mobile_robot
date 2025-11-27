from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():
    pkg_path = FindPackageShare('world')

    return LaunchDescription([
        #IncludeLaunchDescription(
        #    PythonLaunchDescriptionSource([
        #        PathJoinSubstitution([
        #            FindPackageShare('nav2_bringup'),
        #            'launch',
        #            'navigation_launch.py'
        #        ])
        #    ]),
        #),
        #Node(
        #    package='tf2_ros',
        #    executable='static_transform_publisher',
        #    name='static_tf_pub_map_to_odom',
        #    arguments=['--x', '0', '--y', '0', '--z', '0',
        #               '--roll', '0', '--pitch', '0', '--yaw', '0',
        #               '--frame-id', 'map', '--child-frame-id', 'odom'
        #               ],
        #    output='screen',
        #),
        Node(
            package='nav2_map_server',
            executable='map_server',
            name='map_server',
            output='screen',
            parameters=[{'yaml_filename': PathJoinSubstitution([pkg_path, 'map', 'map.yaml']), 
                        'use_sim_time': True}],
        ),
        Node(
            package="nav2_amcl",
            executable="amcl",
            name="amcl",
            parameters=[PathJoinSubstitution([pkg_path, 'config', 'amcl.yaml']), 
                        {"use_sim_time": True}],
        ),
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager_map_server',
            output='screen',
            parameters=[{
                'use_sim_time': True,
                'autostart': True,
                'node_names': ['map_server', 'amcl'],
            }]),
    ])