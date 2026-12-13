import math
import time

import numpy as np
import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_msgs.msg import Float64

from quadruped_gait.gait_scheduler import GaitScheduler


JOINTS = (
    "FL_hip_joint", "FL_thigh_joint", "FL_calf_joint",
    "FR_hip_joint", "FR_thigh_joint", "FR_calf_joint",
    "RL_hip_joint", "RL_thigh_joint", "RL_calf_joint",
    "RR_hip_joint", "RR_thigh_joint", "RR_calf_joint",
)


def leg_ik(px, pz, thigh_length, calf_length):
    reach = math.hypot(px, pz)
    reach = float(np.clip(
        reach,
        abs(thigh_length - calf_length) + 0.005,
        thigh_length + calf_length - 0.005,
    ))
    knee_cos = (
        thigh_length**2 + calf_length**2 - reach**2
    ) / (2.0 * thigh_length * calf_length)
    knee_angle = math.acos(float(np.clip(knee_cos, -1.0, 1.0)))
    calf = knee_angle - math.pi
    hip_sine = calf_length * math.sin(knee_angle) / reach
    thigh = math.atan2(px, pz) + math.asin(
        float(np.clip(hip_sine, -1.0, 1.0))
    )
    return thigh, calf


class GaitController(Node):
    def __init__(self):
        super().__init__("quadruped_gait_controller")
        self.declare_parameter("thigh_length", 0.22)
        self.declare_parameter("calf_length", 0.22)
        self.declare_parameter("foot_reach", 0.42)
        self.declare_parameter("stride_length", 0.10)
        self.declare_parameter("step_height", 0.05)
        self.declare_parameter("control_period", 0.02)
        self.declare_parameter("command_timeout", 0.5)

        self.thigh_length = float(self.get_parameter("thigh_length").value)
        self.calf_length = float(self.get_parameter("calf_length").value)
        self.foot_reach = float(self.get_parameter("foot_reach").value)
        self.stride_length = float(self.get_parameter("stride_length").value)
        self.step_height = float(self.get_parameter("step_height").value)
        self.period = float(self.get_parameter("control_period").value)
        self.command_timeout = float(self.get_parameter("command_timeout").value)

        self.command = np.zeros(3, dtype=np.float64)
        self.last_command_time = time.monotonic()
        self.scheduler = GaitScheduler()
        self.cycle_phase = 0.0
        self.last_update = time.monotonic()
        self.joint_publishers = [
            self.create_publisher(Float64, f"/quadruped/cmd/{joint}", 10)
            for joint in JOINTS
        ]
        self.create_subscription(Twist, "/cmd_vel", self._command_callback, 10)
        self.create_timer(self.period, self._update)
        self.get_logger().info("Listening for Twist commands on /cmd_vel")

    def _command_callback(self, msg):
        self.command[:] = (
            float(np.clip(msg.linear.x, -0.2, 0.35)),
            float(np.clip(msg.linear.y, -0.15, 0.15)),
            float(np.clip(msg.angular.z, -0.4, 0.4)),
        )
        self.last_command_time = time.monotonic()

    def _foot_target(self, phase, stride, duty_factor):
        if phase < duty_factor:
            progress = phase / duty_factor
            return stride * (0.5 - progress), self.foot_reach

        progress = (phase - duty_factor) / (1.0 - duty_factor)
        z = self.foot_reach - self.step_height * math.sin(math.pi * progress)
        return stride * (-0.5 + progress), z

    def _joint_targets(self, gait):
        vx, vy, wz = self.command
        targets = []

        for leg_index, offset in enumerate(gait.phase_offsets):
            phase = (self.cycle_phase + offset) % 1.0
            if gait.name == "stand":
                phase = 0.0
                stride = 0.0
            else:
                base_stride = self.stride_length * float(
                    np.clip(vx / 0.35, -1.0, 1.0)
                )
                turn_sign = 1.0 if leg_index in (1, 3) else -1.0
                stride = base_stride + turn_sign * 0.08 * wz

            px, pz = self._foot_target(
                phase,
                stride,
                gait.duty_factor,
            )
            thigh, calf = leg_ik(
                px,
                pz,
                self.thigh_length,
                self.calf_length,
            )
            left_sign = 1.0 if leg_index in (0, 2) else -1.0
            turn_sign = 1.0 if leg_index in (1, 3) else -1.0
            hip = 0.12 * left_sign * (vy / 0.15) + 0.06 * turn_sign * (wz / 0.4)
            targets.extend((hip, thigh, calf))

        return targets

    def _update(self):
        now = time.monotonic()
        dt = min(now - self.last_update, 0.1)
        self.last_update = now
        if now - self.last_command_time > self.command_timeout:
            self.command[:] = 0.0

        speed = math.hypot(self.command[0], 0.3 * self.command[2])
        gait = self.scheduler.select(speed)
        self.cycle_phase = (
            self.cycle_phase + gait.frequency * dt
        ) % 1.0
        targets = self._joint_targets(gait)

        for publisher, target in zip(self.joint_publishers, targets):
            msg = Float64()
            msg.data = float(target)
            publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = GaitController()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
