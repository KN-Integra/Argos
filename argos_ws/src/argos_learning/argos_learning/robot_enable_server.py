import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool

class robot_enable_server(Node):
    def __init__(self):
        super().__init__("robot_enable_server")
        self.srv = self.create_service(SetBool, "set_enabled", self.service_callback)
        self.enabled = False
        print("Started server")

    def service_callback(self, request, response):
        self.enabled = request.data
        print("Received request:", "enable" if request.data else "disable")
        print("System enabled:", self.enabled)
        response.success = True
        response.message = "Changed status"
        return response

def main(args=None):
    rclpy.init(args=args)
    node = robot_enable_server()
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