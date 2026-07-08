#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""moveit_beeline_demo: 笛卡尔直线路径规划 — ROS 2 + moveit_py 迁移版"""
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose, PoseStamped
from copy import deepcopy
from moveit_py import MoveItPy


class MoveItBeelineDemo(Node):
    def __init__(self):
        super().__init__('moveit_beeline_demo')

        # 读取 cartesian 参数（ROS 2 方式）
        self.declare_parameter('cartesian', True)
        cartesian = self.get_parameter('cartesian').value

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

        # 设置第一个目标位姿
        target_pose = PoseStamped()
        target_pose.header.frame_id = reference_frame
        target_pose.pose.position.x = 0.4
        target_pose.pose.position.y = 0.0
        target_pose.pose.position.z = 0.45
        target_pose.pose.orientation.w = 1.0

        self.arm.set_start_state_to_current_state()
        self.arm.set_pose_target(target_pose.pose, end_effector_link)
        self.plan_and_go()
        time.sleep(1)

        # 获取当前位姿作为起点
        start_pose = self.arm.get_end_effector_pose().pose
        end_pose = deepcopy(start_pose)

        # 构建三角形路径点
        waypoints = [deepcopy(start_pose)]

        # 第二个路径点
        wpose = deepcopy(start_pose)
        wpose.position.z -= 0.2
        wpose.position.y -= 0.1
        waypoints.append(deepcopy(wpose))

        # 第三个路径点
        wpose.position.y += 0.2
        waypoints.append(deepcopy(wpose))

        # 回到起点
        waypoints.append(deepcopy(end_pose))

        if cartesian:
            # 笛卡尔路径规划
            fraction = 0.0
            maxtries = 100
            attempts = 0

            self.arm.set_start_state_to_current_state()
            while fraction < 1.0 and attempts < maxtries:
                plan_result = self.arm.plan_cartesian_path(
                    waypoints, 0.01, 0.0, True)
                fraction = plan_result.fraction
                attempts += 1
                if attempts % 10 == 0:
                    self.get_logger().info(
                        f'尝试 {attempts}/{maxtries}, 覆盖率: {fraction:.1%}')

            if fraction >= 1.0:
                self.get_logger().info('笛卡尔路径规划成功，开始执行')
                self.arm.execute(plan_result.trajectory)
            else:
                self.get_logger().error(
                    f'规划失败: 覆盖率 {fraction:.1%}')
        else:
            # 非笛卡尔模式：逐点规划
            for wp in waypoints:
                self.arm.set_start_state_to_current_state()
                self.arm.set_pose_target(wp, end_effector_link)
                self.plan_and_go()
                time.sleep(1)

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go()
        self.get_logger().info('Beeline Demo 完成')

    def plan_and_go(self):
        result = self.arm.plan()
        if result:
            self.arm.execute(result.trajectory)


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItBeelineDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
