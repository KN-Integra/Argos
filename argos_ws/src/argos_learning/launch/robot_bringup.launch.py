from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    namespace = LaunchConfiguration('namespace')

    namespace_arg = DeclareLaunchArgument(
        'namespace',
        default_value='',
        description='Namespace applied to all nodes (empty = no namespace)',
    )

    publisher = Node(
        package='argos_learning',
        executable='robot_status_publisher',
        name='robot_status_publisher',
        namespace=namespace,
        output='screen',
    )

    subscriber = Node(
        package='argos_learning',
        executable='robot_status_subscriber',
        name='robot_status_subscriber',
        namespace=namespace,
        output='screen',
    )

    enable_server = Node(
        package='argos_learning',
        executable='robot_enable_server',
        name='robot_enable_server',
        namespace=namespace,
        output='screen',
    )

    return LaunchDescription([
        namespace_arg,
        publisher,
        subscriber,
        enable_server,
    ])
