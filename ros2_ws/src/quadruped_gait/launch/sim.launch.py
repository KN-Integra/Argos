import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


JOINTS = (
    "FL_hip_joint", "FL_thigh_joint", "FL_calf_joint",
    "FR_hip_joint", "FR_thigh_joint", "FR_calf_joint",
    "RL_hip_joint", "RL_thigh_joint", "RL_calf_joint",
    "RR_hip_joint", "RR_thigh_joint", "RR_calf_joint",
)


def generate_launch_description():
    ros_gz_sim_share = get_package_share_directory("ros_gz_sim")
    package_share = get_package_share_directory("quadruped_gait")
    world = os.path.join(package_share, "worlds", "quadruped.sdf")
    headless = LaunchConfiguration("headless")

    gazebo_gui = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": f"-r {world}"}.items(),
        condition=UnlessCondition(headless),
    )
    gazebo_headless = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": f"-s -r {world}"}.items(),
        condition=IfCondition(headless),
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            *[
                f"/quadruped/cmd/{joint}@std_msgs/msg/Float64]gz.msgs.Double"
                for joint in JOINTS
            ],
        ],
        parameters=[{"use_sim_time": True}],
        output="screen",
    )

    controller = Node(
        package="quadruped_gait",
        executable="gait_controller",
        parameters=[{"use_sim_time": True}],
        output="screen",
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "headless",
            default_value="false",
            description="Run Gazebo without its GUI.",
        ),
        gazebo_gui,
        gazebo_headless,
        bridge,
        controller,
    ])
