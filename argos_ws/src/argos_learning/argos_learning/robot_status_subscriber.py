import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_srvs.srv import SetBool

class robot_status_subscriber(Node):
    def __init__(self):
        super().__init__("robot__status__subscriber")
        self.subscription_ = self.create_subscription(String, "robot_status", self.message_receiver, 10)

    def message_receiver(self, msg):
        print("Received robot status:", msg.data)
    # def service_done_callback(self, future):
    #     try:
    #         response = future.result
    #         print("Subscriber got response: ", response.message)
    #     except Exception as e:
    #         print("Service error:", e)

def main():
    rclpy.init()
    node = robot_status_subscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
        print("subscriber ended")