'''
Moves all 12 joints one by one and returns them to original positions.
Well visible what is going on when gravity is turned off in the quadruped_world.sdf file and the robot is floating.
run with:
    ros2 run quadruped_gait joint_test
after starting the sim with use_controller set to false (ros2 launch quadruped_gait sim.launch.py use_controller:=false)

'''
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

JOINTS = (
    "FL_hip_joint", "FL_thigh_joint", "FL_calf_joint",
    "FR_hip_joint", "FR_thigh_joint", "FR_calf_joint",
    "RL_hip_joint", "RL_thigh_joint", "RL_calf_joint",
    "RR_hip_joint", "RR_thigh_joint", "RR_calf_joint",
)

LEG_STAND = (0.0, 0.303, -0.605)


class JointSweep(Node):
    def __init__(self):
        super().__init__("joint_sweep")
        self.declare_parameter("delta", 0.08)
        self.delta = self.get_parameter("delta").value

        self.joint_publishers = []
        for joint in JOINTS:
            publisher = self.create_publisher(Float64, f"/quadruped/cmd/{joint}", 10)
            self.joint_publishers.append(publisher)

        self.stand = list(LEG_STAND * 4)

    def send(self, targets):
        for publisher, target in zip(self.joint_publishers, targets):
            msg = Float64()
            msg.data = float(target)
            publisher.publish(msg)

    def run(self):
        time.sleep(1.0)  
        self.send(self.stand)
        time.sleep(1.0)

        for i in range(len(JOINTS)):
            targets = list(self.stand)
            targets[i] = targets[i] + self.delta
            self.get_logger().info(f"Moving {JOINTS[i]}")
            self.send(targets)
            time.sleep(1.0)

            self.send(self.stand)
            time.sleep(1.0)

        self.get_logger().info("Done")


def main(args=None):
    rclpy.init(args=args)
    node = JointSweep()
    node.run()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()