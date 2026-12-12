from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    ld = LaunchDescription()

    namespace_arg = DeclareLaunchArgument(
        "namespace",
        default_value="",
        description="Namespace applied to all launched nodes"
    )

    ns = LaunchConfiguration("namespace")

    robot_publisher = Node(
        package="argos_learning",
        executable="robot_status_publisher",
        namespace=ns,
        output='screen'
    )

    robot_subscriber = Node(
        package='argos_learning',
        executable='robot_status_subscriber',
        namespace=ns,
        output='screen'
    )

    robot_server = Node(
        package='argos_learning',
        executable='robot_enable_server',
        namespace=ns,
        output='screen'
    )

    ld.add_action(namespace_arg)
    ld.add_action(robot_publisher)
    ld.add_action(robot_subscriber)
    ld.add_action(robot_server)

    return ld