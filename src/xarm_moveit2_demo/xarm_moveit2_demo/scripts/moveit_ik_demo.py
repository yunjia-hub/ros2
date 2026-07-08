#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""moveit_ik_demo: 逆运动学演示 — ROS 2 + moveit_py 迁移版"""
import time
from math import pi
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from tf_transformations import quaternion_from_euler
from moveit_py import MoveItPy


class MoveItIkDemo(Node):
    def __init__(self):
        super().__init__('moveit_ik_demo')

        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')

        # 获取末端执行器 link
        end_effector_link = 'gripper_centor_link'
        self.get_logger().info(f'末端执行器: {end_effector_link}')

        # 设置参考坐标系
        reference_frame = 'base_link'
        self.arm.set_pose_reference_frame(reference_frame)

        # 设置允许误差
        self.arm.set_goal_position_tolerance(0.02)
        self.arm.set_goal_orientation_tolerance(0.03)

        # 设置最大速度和加速度缩放
        self.arm.set_max_acceleration_scaling_factor(0.6)
        self.arm.set_max_velocity_scaling_factor(0.35)

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go()
        time.sleep(1)

        # 设置 IK 目标位姿
        target_pose = PoseStamped()
        target_pose.header.frame_id = reference_frame
        target_pose.header.stamp = self.get_clock().now().to_msg()
        target_pose.pose.position.x = 0.3
        target_pose.pose.position.y = 0.1
        target_pose.pose.position.z = 0.25

        # RPY → 四元数
        q = quaternion_from_euler(0, pi / 2, 0)
        target_pose.pose.orientation.x = q[0]
        target_pose.pose.orientation.y = q[1]
        target_pose.pose.orientation.z = q[2]
        target_pose.pose.orientation.w = q[3]
        self.get_logger().info(f'四元数: ({q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f}, {q[3]:.3f})')

        # 设置 IK 目标并执行
        self.arm.set_start_state_to_current_state()
        self.arm.set_pose_target(target_pose.pose, end_effector_link)
        self.plan_and_go()
        time.sleep(1)

        # 沿 X 轴偏移 5cm
        self.arm.set_start_state_to_current_state()
        self.arm.set_pose_target(target_pose.pose, end_effector_link)
        # shift_pose_target 替代：直接修改目标位姿
        target_pose.pose.position.x += 0.05
        self.arm.set_pose_target(target_pose.pose, end_effector_link)
        self.plan_and_go()
        time.sleep(1)

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go()
        self.get_logger().info('IK Demo 完成')

    def plan_and_go(self):
        result = self.arm.plan()
        if result:
            self.arm.execute(result.trajectory)
        else:
            self.get_logger().warn('规划失败')


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItIkDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
