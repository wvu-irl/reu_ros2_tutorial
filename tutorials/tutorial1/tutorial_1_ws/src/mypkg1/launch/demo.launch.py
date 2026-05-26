from launch.launch_description import LaunchDescription

import os
from ament_index_python.packages import get_package_share_directory, get_package_share_path
from launch.actions import (
    GroupAction,
    IncludeLaunchDescription,
    ExecuteProcess,
    DeclareLaunchArgument,
    SetEnvironmentVariable,
    include_launch_description,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, TextSubstitution

import launch
from launch_ros.actions import Node, PushRosNamespace

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description() -> LaunchDescription:
    """
    Two objects of the type `launch_ros.actions.Node`. The parameter values we give here are
    equivalent to the arguments we would give to a `ros2 run` command.
    """

    # `ros2 run mypkg1 talker`
    talker_node = Node(
        package="mypkg1",
        executable="talker",
    )

    # `ros2 run mypkg1 talker`
    listener_node = Node(
        package="mypkg1",
        executable="listener",
    )

    return launch.LaunchDescription(
        [
            talker_node,
            listener_node,
        ]
    )
