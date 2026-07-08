from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'xarm_moveit2_demo'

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
    description='XBot-Arm MoveIt2 motion planning demos',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'fk_demo = xarm_moveit2_demo.scripts.moveit_fk_demo:main',
            'ik_demo = xarm_moveit2_demo.scripts.moveit_ik_demo:main',
            'beeline_demo = xarm_moveit2_demo.scripts.moveit_beeline_demo:main',
            'arcline_demo = xarm_moveit2_demo.scripts.moveit_arcline_demo:main',
            'obstacles_demo = xarm_moveit2_demo.scripts.moveit_obstacles_demo:main',
            'attach_demo = xarm_moveit2_demo.scripts.moveit_attach_object_demo:main',
            'tracker = xarm_moveit2_demo.scripts.xarm_tracker:main',
            'pub_3d_target = xarm_moveit2_demo.scripts.pub_3d_target:main',
            'test_fk_ik = xarm_moveit2_demo.scripts.test_01_fk_ik:main',
            'test_rectangle = xarm_moveit2_demo.scripts.test_02_rectangle:main',
            'test_scene = xarm_moveit2_demo.scripts.test_03_planningscene:main',
            'test_pick_place = xarm_moveit2_demo.scripts.test_04_pick_place:main',
        ],
    },
)
