#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_03_planningscene: 学生练习 — 规划场景碰撞检测 (ROS 2 + moveit_py 迁移版)"""
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from shape_msgs.msg import SolidPrimitive
from moveit_msgs.msg import CollisionObject, ObjectColor
from moveit_py import MoveItPy


class MoveItPlanningSceneDemo(Node):
    def __init__(self):
        super().__init__('test_03_planningscene')

        self.moveit = MoveItPy(node=self)
        self.arm = self.moveit.get_planning_component('xarm')

        # 获取规划场景
        self.scene_monitor = self.moveit.get_planning_scene_monitor()

        # 允许重规划
        self.arm.allow_replanning(True)
        self.arm.set_goal_position_tolerance(0.02)
        self.arm.set_goal_orientation_tolerance(0.03)
        self.arm.set_max_velocity_scaling_factor(0.5)
        self.arm.set_max_acceleration_scaling_factor(0.5)

        # 回到 Home
        self.arm.set_named_target('Home')
        self.plan_and_go()
        time.sleep(1)

        # TODO：在规划场景中添加一个桌子
        # 1. 创建 CollisionObject
        # 2. 设置 id = 'table'
        # 3. 设置 SolidPrimitive(BOX, size=[1.0, 1.0, 0.02])
        # 4. 设置位姿（桌面在 z=-0.3 处）
        # 5. 调用 self.scene_monitor.___________(obj)

        table = CollisionObject()
        table.id = 'table'
        table.primitives.append(SolidPrimitive(type=SolidPrimitive.BOX,
                                               dimensions=[1.0, 1.0, 0.02]))
        table_pose = PoseStamped()
        table_pose.header.frame_id = 'base_link'
        table_pose.pose.position.z = _____  # TODO: 填写 z 坐标
        table_pose.pose.orientation.w = 1.0
        table.primitive_poses.append(table_pose.pose)
        table.operation = CollisionObject.ADD
        self.scene_monitor.___________(table)  # TODO: 填写方法名

        time.sleep(1)

        # TODO：添加一个盒子（障碍物）到规划场景中
        box = CollisionObject()
        box.id = 'obstacle_box'
        box.primitives.append(SolidPrimitive(type=SolidPrimitive.BOX,
                                            dimensions=[0.1, 0.1, 0.1]))
        box_pose = PoseStamped()
        box_pose.header.frame_id = 'base_link'
        box_pose.pose.position.x = 0.35
        box_pose.pose.position.y = 0.0
        box_pose.pose.position.z = 0.05
        box_pose.pose.orientation.w = 1.0
        box.primitive_poses.append(box_pose.pose)
        box.operation = CollisionObject.ADD
        self.scene_monitor.___________(box)  # TODO: 填写方法名

        time.sleep(1)

        # TODO：将物体附着到末端执行器上
        # 1. 先移除可能存在的旧附着
        # self.scene_monitor.___________('gripper_centor_link', 'obstacle_box')
        # 2. 创建 AttachedCollisionObject
        # 3. 用 process_attached_collision_object() 添加附着

        # TODO：分离物体
        # self.scene_monitor.___________('gripper_centor_link', 'obstacle_box')

        # 清理场景
        table.operation = CollisionObject.REMOVE
        self.scene_monitor.process_collision_object(table)
        box.operation = CollisionObject.REMOVE
        self.scene_monitor.process_collision_object(box)

        self.arm.set_named_target('Home')
        self.plan_and_go()
        self.get_logger().info('PlanningScene Demo 完成')

    def plan_and_go(self):
        result = self.arm.plan()
        if result:
            self.arm.execute(result.trajectory)


def main(args=None):
    rclpy.init(args=args)
    try:
        MoveItPlanningSceneDemo()
    except Exception as e:
        print(f'Error: {e}')
    rclpy.shutdown()


if __name__ == '__main__':
    main()
