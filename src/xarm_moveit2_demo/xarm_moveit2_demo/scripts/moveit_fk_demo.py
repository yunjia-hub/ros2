#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""moveit_fk_demo: 正运动学演示 — ROS 2 + moveit_py 迁移版"""
import time
import rclpy
from rclpy.node import Node
from moveit_py import MoveItPy
from moveit_py.planning import PlanningComponent


class MoveItFkDemo(Node):
    def __init__(self):
        super().__init__('moveit_fk_demo')

        # 初始化 MoveItPy (替代 moveit_commander.roscpp_initialize)
        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')
        self.gripper = self.moveit.get_planning_component('gripper')

        self.get_logger().info('MoveIt FK Demo 启动')

        # 设置机械臂的目标关节位姿（六个关节全为0 = 初始位置）
        joint_positions = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        self.set_and_execute(self.arm, joint_positions)
        time.sleep(1)

        # 设置机械臂目标关节位姿
        joint_positions = [-0.664, -0.775, 0.675, -1.241, -0.473, -1.281]
        self.set_and_execute(self.arm, joint_positions)
        time.sleep(1)

        # 手爪张开
        gripper_open = [0.65, 0.65]
        self.set_and_execute(self.gripper, gripper_open)
        time.sleep(1)

        # 手爪闭合
        gripper_close = [0.0, 0.0]
        self.set_and_execute(self.gripper, gripper_close)
        time.sleep(1)

        # 回到 Home 位姿
        self.arm.set_named_target('Home')
        plan_result = self.arm.plan()
        if plan_result:
            self.arm.execute(plan_result.trajectory)
        time.sleep(1)

        self.get_logger().info('FK Demo 完成')

    def set_and_execute(self, component, joint_positions):
        """设置关节目标并执行"""
        component.set_start_state_to_current_state()
        component.set_joint_value_target(joint_positions)
        plan_result = component.plan()
        if plan_result:
            component.execute(plan_result.trajectory)
            self.get_logger().info(f'关节目标: {joint_positions}')
        else:
            self.get_logger().warn('规划失败')


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItFkDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
