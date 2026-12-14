import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import SetBool


class RobotEnableServer(Node):
    def __init__(self):
        super().__init__('robot_enable_server')
        # software-only flag, does not control any hardware
        self.enabled = False
        # relative name (no leading "/") so namespaces work in Part 4
        self.srv = self.create_service(
            SetBool, 'set_enabled', self.set_enabled_callback)
        self.get_logger().info(f'System enabled: {self.enabled}')

    def set_enabled_callback(self, request, response):
        action = 'enable' if request.data else 'disable'
        self.get_logger().info(f'Received request: {action}')

        self.enabled = request.data

        response.success = True
        response.message = 'System enabled' if self.enabled else 'System disabled'
        self.get_logger().info(f'System enabled: {self.enabled}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = RobotEnableServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
