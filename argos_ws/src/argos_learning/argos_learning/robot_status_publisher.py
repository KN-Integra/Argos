import rclpy

from rclpy.node import Node
from std_msgs.msg import String


class robot_status_publisher(Node):
    def __init__(self):
        super().__init__("robot_status_publisher")
        self.publisher_ = self.create_publisher(String, "robot_status", 10)
        self.create_timer(1, self.timer_callback)
        self.status = "IDLE"

    def publish_status(self, ):
        msg = String(data = self.status)
        self.publisher_.publish(msg)
        print("Publishing:", self.status)
    def timer_callback(self):
        self.publish_status()


def main(args=None):
    rclpy.init(args=args)
    node = robot_status_publisher()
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