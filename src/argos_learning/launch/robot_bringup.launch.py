from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    ld = LaunchDescription()

    robot_publisher = Node(
        package="argos_learning",
        executable="robot_status_publisher"
    )

    robot_subscriber = Node(
        package='argos_learning',
        executable='robot_status_subscriber'
    )

    robot_server = Node(
        package='argos_learning',
        executable='robot_enable_server'
    )

    ld.add_action(robot_publisher)
    ld.add_action(robot_subscriber)
    ld.add_action(robot_server)

    return ld