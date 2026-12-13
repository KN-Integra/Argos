# Quadruped Robot Starter

A small ROS 2 and Gazebo Harmonic starter for experimenting with a basic
quadruped gait. It includes a simple example robot, an open-loop gait
scheduler, and two-link leg inverse kinematics. The original project is left
untouched.

The model and gait are examples, not a finished locomotion controller. Expect
to tune the body, leg geometry, joint limits, gains, and gait for your robot.

## Requirements

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Harmonic and `ros_gz_sim` / `ros_gz_bridge`
- `colcon`

## Build

```bash
cd ~/Desktop/robotics/quadruped-robot-starter/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Run the example

In Terminal 1:

```bash
cd ~/Desktop/robotics/quadruped-robot-starter/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch quadruped_gait sim.launch.py
```

For a headless run, add `headless:=true` to the launch command.

In Terminal 2, send a forward command:

```bash
cd ~/Desktop/robotics/quadruped-robot-starter/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.1}}" --rate 10
```

Press Ctrl+C in Terminal 2 to stop publishing; the controller returns to its
stand pose after the command timeout. Press Ctrl+C in Terminal 1 to stop the
simulation. The example uses position targets and an open-loop gait; it has no
foot-contact feedback or balance controller.

## Customize

- Edit `worlds/quadruped.sdf` to change the example body, links, inertias,
  collision geometry, joint axes, limits, and Gazebo position-controller
  gains.
- Edit `quadruped_gait/gait_controller.py` to change joint names, leg lengths,
  stride, step height, command limits, and IK.
- Edit `quadruped_gait/gait_scheduler.py` to change gait phase offsets,
  frequency, and stance ratio.
- Keep each Gazebo joint controller topic in sync with the ROS-to-Gazebo
  bridge topics in `launch/sim.launch.py`.
- If you change the robot's joint names, update both the controller's
  `JOINTS` list and the model/bridge topics.

The gait assumes a 3-DOF leg ordered hip-roll, thigh-pitch, calf-pitch, and
expects legs in FL, FR, RL, RR order. Adjust the algorithm and model together
for a different joint layout.
