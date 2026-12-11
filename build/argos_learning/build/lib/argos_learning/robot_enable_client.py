import sys
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool
class RobotEnableClient(Node):
    def __init__(self):
        super().__init__('enabled_client')
        self.client_ = self.create_client(SetBool, 'set_enabled')

        while not self.client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().warning("Waiting for /set_enabled service...")

    def send_request(self, enable: bool):
        request = SetBool.Request()
        request.data = enable

        future = self.client_.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            res = future.result()
            if res is not None:
                self.get_logger().info(f"Success: {res.success}, meassage: {res.message}")
        else:
            self.get_logger().error(f"Service call failed: {future.exception()}")

def parse_bool_arg(argv: list[str]) -> bool:
    if len(argv) > 1:
        val = argv[1].strip().lower()
        if val in ("true", "1", "enable"):
            return True
        if val in ("false", "0", "disable"):
            return False
    return True

def main(args=None):
    rclpy.init(args=args)
    enable_state = parse_bool_arg(sys.argv)
    node = RobotEnableClient()
    
    try:
        node.send_request(enable_state)

    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
