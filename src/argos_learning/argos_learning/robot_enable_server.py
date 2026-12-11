import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class RobotEnableServer(Node):
    def __init__(self):
        super().__init__("set_enabled")
        self.server_ = self.create_service(SetBool, "set_enabled", self.service_callback)
        self.enable_ = False
        self.get_logger().info("Server has started")

        

    def service_callback(self, request: SetBool.Request, response: SetBool.Response):
        self.enable_ = bool(request.data)

        action = 'enable' if self.enable_ else 'disable'
        self.get_logger().info(f"Received request: {action}")
        self.get_logger().info(f"System enabled: {self.enable_}")

        response.success = True
        response.message = f"System {action}d successfully"
        return response

def main(args=None):
    rclpy.init(args=args)
    node = RobotEnableServer()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

    