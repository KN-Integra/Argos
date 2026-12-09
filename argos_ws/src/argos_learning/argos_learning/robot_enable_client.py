import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool

class robot_enable_client(Node):
    def __init__(self):
        super().__init__("robot_enable_client")
        self.client_ = self.create_client(SetBool, "set_enabled")
        self.send_request()

    def send_request(self, data = input("enabled/disabled: ")=="enabled"):
        rq = SetBool.Request(data = data)
        while not self.client_.wait_for_service(timeout_sec = 1.0):
            print("waiting for server...")
        future = self.client_.call_async(rq)
        future.add_done_callback(self.service_done_callback)
    def service_done_callback(self, future):
        try:
            print("client got back: ", future.result().message)
            self.send_request(input("enabled/disabled: ")=="enabled")
        except Exception as e:
            print("Service error:", e)

def main(args=None):
    rclpy.init(args=args)
    node = robot_enable_client()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
        print("publisher ended")

if __name__=="__main__":
    main()