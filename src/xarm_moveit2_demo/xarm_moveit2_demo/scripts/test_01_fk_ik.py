#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_01_fk_ik: 学生练习 — 正逆运动学 (ROS 2 + moveit_py 迁移版)"""
import time
from math import pi
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from tf_transformations import quaternion_from_euler
from moveit_py import MoveItPy


class MoveItIkFKDemo(Node):
    def __init__(self):
        super().__init__('test_01_fk_ik')

        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')

        # TODO：获取xarm规划组末端执行器link，保存到end_effector_link变量中
        end_effector_link = '___________'  # 提示：gripper_centor_link

        reference_frame = 'base_link'
        self.arm.set_pose_reference_frame(reference_frame)

        # TODO：当运动规划失败后，允许重新规划
        # self.arm.___________  # 提示：allow_replanning(True)

        self.arm.set_goal_position_tolerance(0.02)
        self.arm.set_goal_orientation_tolerance(0.03)

        # TODO：设置末端执行器的目标位姿target_pose
        #       target_pose的位置坐标xyz为（0.3, -0.3, 0.3）
        #       target_pose的姿态用RPY欧拉角表示为（0, 0, -pi/4）
        #       Tips:使用quaternion_from_euler(roll, pitch, yaw)函数
        target_pose = PoseStamped()
        target_pose.header.frame_id = reference_frame
        target_pose.pose.position.x = ___  # 填写 x
        target_pose.pose.position.y = ___  # 填写 y
        target_pose.pose.position.z = ___  # 填写 z
        q = quaternion_from_euler(___ , ___ , ____)  # 填写 R、P、Y
        target_pose.pose.orientation.x = q[0]
        target_pose.pose.orientation.y = q[1]
        target_pose.pose.orientation.z = q[2]
        target_pose.pose.orientation.w = q[3]

        # TODO：设置机器臂当前的状态作为运动初始状态
        # self.arm.___________  # 提示：set_start_state_to_current_state()

        # TODO：设置机械臂终端运动的目标位姿为target_pose
        # self.arm.___________  # 提示：set_pose_target(target_pose.pose, end_effector_link)

        # TODO：进行轨迹规划并执行轨迹让机械臂运动到target_pose
        # plan_result = self.arm.___________()  # 提示：plan()
        # if plan_result:
        #     self.arm.___________(plan_result.trajectory)  # 提示：execute()
        # else:
        #     self.get_logger().error('规划失败')

        time.sleep(1)

        # 设置关节目标位姿（正运动学）
        target_joint_positions = [-0.9, -1.0, 0.2, 0.9, -0.76, 1.5]

        # TODO：使用set_joint_value_target()设置机械臂的目标关节位置
        # self.arm.set_start_state_to_current_state()
        # self.arm.___________(target_joint_positions)

        # TODO：进行轨迹规划并执行轨迹
        # plan_result = self.arm.___________()
        # if plan_result:
        #     self.arm.___________(plan_result.trajectory)

        time.sleep(1)

        # TODO: 使用set_named_target()设置目标为 "Home" 并控制机械臂回到初始化位置
        # self.arm.___________('Home')
        # self.___________()  # 提示：plan_and_go()

        self.get_logger().info('FkIk Demo 完成')

    def plan_and_go(self):
        result = self.arm.plan()
        if result:
            self.arm.execute(result.trajectory)


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItIkFKDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
