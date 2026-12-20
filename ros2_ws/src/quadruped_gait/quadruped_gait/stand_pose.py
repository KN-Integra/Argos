import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

JOINTS = (
    "FL_hip_joint", "FL_thigh_joint", "FL_calf_joint",
    "FR_hip_joint", "FR_thigh_joint", "FR_calf_joint",
    "RL_hip_joint", "RL_thigh_joint", "RL_calf_joint",
    "RR_hip_joint", "RR_thigh_joint", "RR_calf_joint",
)

Leg_Stand = (0.0,0.303,-0.605)

class StandPose(Node):
    def __init__(self):
        super().__init__("StandPose")
        #tworzymy objekty(?) dla gazebo wszytskie stawy itd 
        self.joint_publishers=[]
        for joint in JOINTS:
            publisher = self.create_publisher(Float64, f"/quadruped/cmd/{joint}", 10)
            self.joint_publishers.append(publisher)


        self.targets = Leg_Stand *4
        #em no leg stand dla jednej nogi to *4 nogi 

        self.timer = self.create_timer(0.02, self.timer_callback)

    def timer_callback(self):
        for publisher, target in zip(self.joint_publishers, self.targets):
            msg = Float64()
            msg.data = float(target)
            publisher.publish(msg)

       





def main(args=None):
    rclpy.init(args=args)
    node = StandPose()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == "__main__":
    main()