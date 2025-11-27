from launch import LaunchDescription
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
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([
                    FindPackageShare('slam_toolbox'),
                    'launch',
                    'online_async_launch.py'
                ])
            ]),
            launch_arguments={
                'slam_params_file': PathJoinSubstitution([pkg_path, 'config', 'slam.yaml']),
            }.items()
        ),
    ])