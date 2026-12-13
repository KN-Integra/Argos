import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/malex/Desktop/robotics/quadruped-robot-starter/ros2_ws/install/quadruped_gait'
