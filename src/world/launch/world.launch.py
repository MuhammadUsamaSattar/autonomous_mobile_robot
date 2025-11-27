from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.actions import SetEnvironmentVariable, ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
import os
from ament_index_python.packages import get_package_prefix


def generate_launch_description():
    pkg_path = FindPackageShare('world')
    curr_path = os.path.dirname(os.path.realpath(__file__))

    sdf_file = os.path.join(os.path.abspath(os.path.join(curr_path, os.pardir, 'models', 'X2', 'model.sdf')))
    with open(sdf_file, 'r') as infp:
        robot_desc = infp.read()

    return LaunchDescription([
        SetEnvironmentVariable(
            'GZ_SIM_RESOURCE_PATH',
            os.path.join(get_package_prefix('world'), 'share'),
        ),
        ExecuteProcess(
            cmd=['gz', 'sim', '-r', PathJoinSubstitution([pkg_path, 'worlds', 'husarion_world.sdf']), 
                 '--gui-config', PathJoinSubstitution([pkg_path, 'config', 'gui.config'])],
            output='screen'),
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_node',
            output='screen',
            parameters=[PathJoinSubstitution([pkg_path, 'config', 'ekf.yaml']), 
                        {'use_sim_time': True}]
        ),
        Node(
            package="ros_gz_bridge",
            executable='parameter_bridge',
            parameters=[{'config_file': PathJoinSubstitution([pkg_path, 'config', 'gz_bridge.yaml'])}]
        ),
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            arguments=[sdf_file],
            parameters=[
                {'use_sim_time': True}
            ]
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='both',
            parameters=[
                {'use_sim_time': True},
                {'robot_description': robot_desc},
            ]
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            parameters=[
                {'use_sim_time': True},
            ],
            arguments=[('-d', PathJoinSubstitution([pkg_path, 'config', 'rviz.rviz']))],
        ),
    ])