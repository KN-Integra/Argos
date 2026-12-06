import rclpy

from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusSubscriber(Node):
    def __init__(self):
        super().__init__("robot_status_subscrber")
        self.subscriber_ = self.create_subscription(String, "robot_status", self.listener_callback, 10)

    def get_msg(self, recieved_msg):
        self.get_logger().info(recieved_msg.data)
    
    def listener_callback(self, recieved_msg):
        self.get_msg(recieved_msg)

def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()