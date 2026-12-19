from glob import glob
import os

from setuptools import find_packages, setup


package_name = "quadruped_gait"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        ("share/" + package_name, ["package.xml"]),
        (
            os.path.join("share", package_name, "launch"),
            glob("launch/*.launch.py"),
        ),
        (
            os.path.join("share", package_name, "worlds"),
            glob("worlds/*.sdf"),
        ),
        (
            os.path.join("share", package_name, "urdf"),
            glob("urdf/*.urdf"),
        ),
        (
            os.path.join("share", package_name, "hook"),
            glob("hook/*.dsv"),
        ),
    ],
    install_requires=["setuptools", "numpy"],
    zip_safe=True,
    maintainer="Robot Team",
    maintainer_email="robot-team@example.com",
    description="Minimal quadruped gait and inverse-kinematics Gazebo starter.",
    license="TODO",
    entry_points={
        "console_scripts": [
            "gait_controller = quadruped_gait.gait_controller:main",
            "stand_pose = quadruped_gait.stand_pose:main",
            "joint_test = quadruped_gait.joint_test:main",
        ],
    },
)
