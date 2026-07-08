import os

from ament_index_python.packages import get_package_prefix, get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, EnvironmentVariable
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    package_share = get_package_share_directory("robot_sim_demo_ros2")
    package_share_parent = os.path.dirname(package_share)

    model = os.path.join(package_share, "urdf", "xbot.urdf.xacro")
    rviz_config = os.path.join(package_share, "rviz", "sim.rviz")
    world = os.path.join(package_share, "worlds", "museum.sdf")
    gui_config = os.path.join(package_share, "gui", "museum.gui.config")
    model_resource_path = os.path.join(package_share, "models")
    controller_manager_config = os.path.join(package_share, "config", "controller_manager.yaml")
    diff_drive_controller_config = os.path.join(package_share, "config", "diff_drive_controller.yaml")
    wheel_velocity_controller_config = os.path.join(package_share, "config", "wheel_velocity_controller.yaml")
    twist_mux_locks = os.path.join(package_share, "config", "twist_mux_locks.yaml")
    twist_mux_config = os.path.join(package_share, "config", "twist_mux_topics.yaml")
    gz_launch = os.path.join(get_package_share_directory("ros_gz_sim"), "launch", "gz_sim.launch.py")
    gz_ros2_control_lib = os.path.join(get_package_prefix("gz_ros2_control"), "lib")

    robot_description = {
        "robot_description": Command(
            [
                "xacro ",
                model,
                " use_gazebo:=true",
                " enable_depth_camera:=false",
                " controller_manager_config:=",
                controller_manager_config,
                " diff_drive_controller_config:=",
                diff_drive_controller_config,
            ]
        )
    }

    return LaunchDescription(
        [
            SetEnvironmentVariable(
                name="GZ_SIM_SYSTEM_PLUGIN_PATH",
                value=[gz_ros2_control_lib, os.pathsep, EnvironmentVariable("GZ_SIM_SYSTEM_PLUGIN_PATH", default_value="")],
            ),
            SetEnvironmentVariable(
                name="IGN_GAZEBO_SYSTEM_PLUGIN_PATH",
                value=[gz_ros2_control_lib, os.pathsep, EnvironmentVariable("IGN_GAZEBO_SYSTEM_PLUGIN_PATH", default_value="")],
            ),
            SetEnvironmentVariable(
                name="GZ_SIM_RESOURCE_PATH",
                value=[
                    model_resource_path,
                    os.pathsep,
                    package_share_parent,
                    os.pathsep,
                    package_share,
                    os.pathsep,
                    EnvironmentVariable("GZ_SIM_RESOURCE_PATH", default_value=""),
                ],
            ),
            SetEnvironmentVariable(
                name="IGN_GAZEBO_RESOURCE_PATH",
                value=[
                    model_resource_path,
                    os.pathsep,
                    package_share_parent,
                    os.pathsep,
                    package_share,
                    os.pathsep,
                    EnvironmentVariable("IGN_GAZEBO_RESOURCE_PATH", default_value=""),
                ],
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(gz_launch),
                launch_arguments={
                    "gz_args": f"-r --gui-config {gui_config} {world}",
                    "on_exit_shutdown": "true",
                }.items(),
            ),
            Node(
                package="robot_state_publisher",
                executable="robot_state_publisher",
                parameters=[robot_description, {"use_sim_time": True}],
                output="screen",
            ),
            Node(
                package="robot_sim_demo_ros2",
                executable="ros2_control_runner",
                name="wheel_velocity_control_runner",
                parameters=[
                    {
                        "controller_name": "wheel_velocity_controller",
                        "controller_type": "velocity_controllers/JointGroupVelocityController",
                        "controller_config": wheel_velocity_controller_config,
                        "deactivate_controllers": ["diff_drive_base_controller"],
                    }
                ],
                output="screen",
            ),
            Node(
                package="robot_sim_demo_ros2",
                executable="gazebo_interface_bridge",
                name="gazebo_interface_bridge",
                parameters=[
                    {"use_sim_time": True},
                    {
                        "initial_x": 0.0,
                        "initial_y": 0.0,
                        "initial_yaw": 0.0,
                    },
                ],
                output="screen",
            ),
            TimerAction(
                period=2.0,
                actions=[
                    Node(
                        package="ros_gz_sim",
                        executable="create",
                        arguments=[
                            "-world",
                            "default",
                            "-topic",
                            "robot_description",
                            "-name",
                            "xbot",
                            "-x",
                            "0.0",
                            "-y",
                            "0.0",
                            "-z",
                            "0.25",
                            "-Y",
                            "0.0",
                        ],
                        output="screen",
                    )
                ],
            ),
            Node(
                package="twist_mux",
                executable="twist_mux",
                name="twist_mux",
                parameters=[twist_mux_locks, twist_mux_config],
                remappings=[("/cmd_vel_out", "cmd_vel")],
                output="screen",
            ),
            Node(
                package="robot_sim_demo_ros2",
                executable="fake_laser",
                name="fake_laser",
                parameters=[{"use_sim_time": True, "map_yaml": ""}],
                output="screen",
            ),
            Node(
                package="rviz2",
                executable="rviz2",
                arguments=["-d", rviz_config],
                parameters=[{"use_sim_time": True}],
                output="screen",
            ),
        ]
    )
