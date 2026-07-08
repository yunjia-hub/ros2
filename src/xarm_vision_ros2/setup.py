from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'xarm_vision_ros2'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ROS Academy',
    maintainer_email='student@example.com',
    description='XBot-Arm vision-guided pick-and-place',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'ar_tags_pose = xarm_vision_ros2.scripts.ar_tags_pose:main',
            'cv_bridge_demo = xarm_vision_ros2.scripts.cv_bridge_demo:main',
            'color_detection = xarm_vision_ros2.scripts.color_detection_demo:main',
            'pub_camera_tf = xarm_vision_ros2.scripts.pub_camera_TF:main',
            'cycle_pickup = xarm_vision_ros2.scripts.cycle_vision_pickup:main',
        ],
    },
)
