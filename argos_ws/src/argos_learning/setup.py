from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'argos_learning'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='krzko',
    maintainer_email='krzko@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'robot_status_publisher = argos_learning.robot_status_publisher:main',
            'robot_status_subscriber = argos_learning.robot_status_subscriber:main',
            'robot_enable_client = argos_learning.robot_enable_client:main',
            'robot_enable_server = argos_learning.robot_enable_server:main'
        ],
    },
)
