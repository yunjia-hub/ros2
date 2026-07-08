#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_02_rectangle: 学生练习 — 笛卡尔矩形路径规划 (ROS 2 + moveit_py 迁移版)"""
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose
from copy import deepcopy
from moveit_py import MoveItPy


class MoveItRectangleDemo(Node):
    def __init__(self):
        super().__init__('test_02_rectangle')

        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')

        reference_frame = 'base_link'
        self.arm.set_pose_reference_frame(reference_frame)
        self.arm.set_goal_position_tolerance(0.005)
        self.arm.set_goal_orientation_tolerance(0.005)
        end_effector_link = 'gripper_centor_link'

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go()
        time.sleep(1)

        # 移动端点到矩形起点 (0.3, -0.3, 0.3)
        target_pose = Pose()
        target_pose.position.x = 0.3
        target_pose.position.y = -0.3
        target_pose.position.z = 0.3
        target_pose.orientation.w = 1.0

        self.arm.set_start_state_to_current_state()
        self.arm.set_pose_target(target_pose, end_effector_link)
        self.plan_and_go()
        time.sleep(1)

        # TODO：构建矩形的4个路径点
        # 矩形: 0.3x0.6m, 逆时针
        # 路径点1: 当前位姿 (0.3, -0.3, 0.3)
        # 路径点2: x不变, y增加 0.6 → (0.3, 0.3, 0.3)
        # 路径点3: x不变, y不变, z增加 0.3 → (0.3, 0.3, 0.6)
        # 路径点4: x不变, y减少 0.6 → (0.3, -0.3, 0.6)
        # 路径点5: 回到起点 (0.3, -0.3, 0.3)

        waypoints = []
        start_pose = self.arm.get_end_effector_pose().pose

        wpose = deepcopy(start_pose)
        waypoints.append(deepcopy(wpose))

        wpose.position.y += 0.6  # 路径点2
        waypoints.append(deepcopy(wpose))

        wpose.position.z += 0.3  # 路径点3
        waypoints.append(deepcopy(wpose))

        wpose.position.y -= 0.6  # 路径点4
        waypoints.append(deepcopy(wpose))

        waypoints.append(deepcopy(start_pose))  # 回到起点

        # TODO：笛卡尔路径规划
        self.arm.set_start_state_to_current_state()
        fraction = 0.0
        maxtries = 100
        attempts = 0

        while fraction < 1.0 and attempts < maxtries:
            # 提示：使用 self.arm.___________()
            plan_result = self.arm.plan_cartesian_path(
                ________,  # waypoints
                ____,      # eef_step = 0.01
                ____,      # jump_threshold = 0.0
                _____)     # avoid_collisions = True
            fraction = plan_result.fraction
            attempts += 1

        if fraction >= 1.0:
            self.get_logger().info('矩形路径规划成功')
            # 提示：self.arm.___________(plan_result.trajectory)
        else:
            self.get_logger().error(f'规划失败: {fraction:.1%}')

        self.arm.set_named_target('Home')
        self.plan_and_go()
        self.get_logger().info('Rectangle Demo 完成')

    def plan_and_go(self):
        result = self.arm.plan()
        if result:
            self.arm.execute(result.trajectory)


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItRectangleDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
