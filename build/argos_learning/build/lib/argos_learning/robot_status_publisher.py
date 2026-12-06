import rclpy

from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusPublisher(Node):
    def __init__(self):
        super().__init__("robot_status_publisher")
        self.publisher_ = self.create_publisher(String, "robot_status", 10)
        self.create_timer(1.0, self.timer_callback)
    
    def publish_msg(self):
        msg = String()
        msg.data = "WALKING"
        self.publisher_.publish(msg)

    def timer_callback(self):
        self.publish_msg()



def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusPublisher()
    node.publish_msg()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
