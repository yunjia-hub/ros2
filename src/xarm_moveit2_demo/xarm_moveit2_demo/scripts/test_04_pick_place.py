#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_04_pick_place: 学生练习 — Pick & Place (ROS 2 + moveit_py 迁移版)"""
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from shape_msgs.msg import SolidPrimitive
from moveit_msgs.msg import CollisionObject
from moveit_py import MoveItPy


class MoveItPickPlaceDemo(Node):
    def __init__(self):
        super().__init__('test_04_pick_place')

        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')
        self.gripper = self.moveit.get_planning_component('gripper')
        self.scene_monitor = self.moveit.get_planning_scene_monitor()

        self.arm.allow_replanning(True)
        self.arm.set_goal_position_tolerance(0.02)
        self.arm.set_goal_orientation_tolerance(0.03)

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go(self.arm)
        time.sleep(1)

        table_id = 'table'
        target_id = 'target'

        # 清理场景
        self.clean_scene(table_id, target_id)

        # TODO：在规划场景中添加桌子
        # 桌子的尺寸 [l, w, h] = [1.0, 1.2, 0.02]
        table = CollisionObject()
        table.id = table_id
        table.primitives.append(SolidPrimitive(
            type=SolidPrimitive.BOX,
            dimensions=[____, ____, ____]))  # TODO: 填写尺寸
        table_pose = PoseStamped()
        table_pose.header.frame_id = 'base_link'
        table_pose.pose.position.z = -0.01
        table_pose.pose.orientation.w = 1.0
        table.primitive_poses.append(table_pose.pose)
        table.operation = CollisionObject.ADD
        self.scene_monitor.___________(table)  # TODO

        # TODO：添加目标物体
        target = CollisionObject()
        target.id = target_id
        target.primitives.append(SolidPrimitive(
            type=SolidPrimitive.BOX,
            dimensions=[0.05, 0.05, 0.23]))
        target_pose = PoseStamped()
        target_pose.header.frame_id = 'base_link'
        target_pose.pose.position.x = 0.47
        target_pose.pose.position.y = 0.0
        target_pose.pose.position.z = 0.115
        target_pose.pose.orientation.w = 1.0
        target.primitive_poses.append(target_pose.pose)
        target.operation = CollisionObject.ADD
        self.scene_monitor.___________(target)  # TODO

        time.sleep(1)

        # TODO：使用 IK 规划抓取目标物体
        # 1. 设置抓取位姿（物体上方）
        # 2. 打开手爪
        # 3. 移动到预抓取位姿
        # 4. 闭合手爪
        # 5. 抬起物体

        # TODO：使用 IK 规划放置目标物体
        # 1. 设置放置位姿
        # 2. 移动到放置位置
        # 3. 打开手爪
        # 4. 让机械臂回到 Home

        # 清理场景
        self.clean_scene(table_id, target_id)
        self.arm.set_named_target('Home')
        self.plan_and_go(self.arm)
        self.get_logger().info('PickPlace Demo 完成')

    def clean_scene(self, table_id, target_id):
        for obj_id in [table_id, target_id]:
            try:
                obj = CollisionObject()
                obj.id = obj_id
                obj.operation = CollisionObject.REMOVE
                self.scene_monitor.process_collision_object(obj)
            except Exception:
                pass

    def plan_and_go(self, component):
        result = component.plan()
        if result:
            component.execute(result.trajectory)


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItPickPlaceDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
