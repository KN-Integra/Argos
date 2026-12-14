import os
from glob import glob

from setuptools import setup

package_name = 'argos_learning'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jono',
    maintainer_email='jono@todo.todo',
    description='ROS 2 fundamentals learning package for ARGOS',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'robot_status_publisher = argos_learning.robot_status_publisher:main',
            'robot_status_subscriber = argos_learning.robot_status_subscriber:main',
            'robot_enable_server = argos_learning.robot_enable_server:main',
            'robot_enable_client = argos_learning.robot_enable_client:main',
        ],
    },
)
