import sys

import rclpy
from rclpy.node import Node
from rclpy.utilities import remove_ros_args
from std_srvs.srv import SetBool


class RobotEnableClient(Node):
    def __init__(self):
        super().__init__('robot_enable_client')
        self.client = self.create_client(SetBool, 'set_enabled')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for set_enabled service...')

    def send_request(self, enable):
        request = SetBool.Request()
        request.data = enable
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)

    argv = remove_ros_args(sys.argv)
    if len(argv) < 2 or argv[1].lower() not in ('true', 'false'):
        print('Usage: ros2 run argos_learning robot_enable_client true|false')
        rclpy.shutdown()
        return
    enable = argv[1].lower() == 'true'

    node = RobotEnableClient()
    response = node.send_request(enable)
    node.get_logger().info(
        f'Response: success={response.success}, message="{response.message}"')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
