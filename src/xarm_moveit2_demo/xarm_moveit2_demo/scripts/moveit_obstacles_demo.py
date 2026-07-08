#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
from math import pi
from copy import deepcopy

import rclpy
from rclpy.node import Node
from moveit_py import MoveItPy
from geometry_msgs.msg import PoseStamped, Pose
from moveit_msgs.msg import PlanningScene, ObjectColor, CollisionObject
from shape_msgs.msg import SolidPrimitive
from tf_transformations import quaternion_from_euler


class MoveItObstaclesDemo(Node):
    def __init__(self):
        super().__init__('moveit_obstacles_demo')

        self.moveit = MoveItPy(node=self)
        self.planning_scene_monitor = self.moveit.get_planning_scene_monitor()
        time.sleep(1)

        self.scene_pub = self.create_publisher(PlanningScene, 'planning_scene', 10)

        arm = self.moveit.get_planning_component('xarm')

        arm.set_goal_position_tolerance(0.02)
        arm.set_goal_orientation_tolerance(0.03)

        arm.allow_replanning(True)

        arm.set_named_target('Home')
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)

        table_id = 'table'
        box_id = 'box'
        sphere_id = 'sphere'

        print("============ Press `Enter` to add a table to the planning scene ...")
        input()

        table_size = [1.0, 1.2, 0.01]
        table_pose = PoseStamped()
        table_pose.header.frame_id = 'base_link'
        table_pose.pose.position.x = 0.0
        table_pose.pose.position.y = 0.0
        table_pose.pose.position.z = -table_size[2] / 2
        table_pose.pose.orientation.w = 1.0

        self.add_box(table_id, table_pose, table_size)
        if self.wait_for_state_update(table_id):
            self.get_logger().info("The table has been successfully added.")
        else:
            self.get_logger().info("Failed to add the table.")

        print(" ")
        print("============ Press `Enter` to add a sphere to the planning scene ...")
        input()

        sphere_radius = 0.12
        sphere_pose = PoseStamped()
        sphere_pose.header.frame_id = 'base_link'
        sphere_pose.pose.position.x = 0.3
        sphere_pose.pose.position.y = 0.2
        sphere_pose.pose.position.z = sphere_radius
        sphere_pose.pose.orientation.w = 1.0
        self.add_sphere(sphere_id, sphere_pose, sphere_radius)
        if self.wait_for_state_update(sphere_id):
            self.get_logger().info("The sphere has been successfully added.")
        else:
            self.get_logger().info("Failed to add the sphere.")

        print(" ")
        print("============ Press `Enter` to add a box to the planning scene ...")
        input()

        box_size = [0.25, 0.05, 0.4]
        box_pose = PoseStamped()
        box_pose.header.frame_id = 'base_link'
        box_pose.pose.position.x = 0.3
        box_pose.pose.position.y = -0.2
        box_pose.pose.position.z = box_size[2] / 2
        box_pose.pose.orientation.w = 1.0
        self.add_box(box_id, box_pose, box_size)
        if self.wait_for_state_update(box_id):
            self.get_logger().info("The box has been successfully added.")
        else:
            self.get_logger().info("Failed to add the box.")

        print(" ")
        print("============ Press `Enter` to change the color of the box and the sphere  ...")
        input()

        box_color = ObjectColor()
        box_color.id = box_id
        box_color.color.r = 0.8
        box_color.color.g = 0.8
        box_color.color.b = 0.0
        box_color.color.a = 1.0
        sphere_color = ObjectColor()
        sphere_color.id = sphere_id
        sphere_color.color.r = 0.8
        sphere_color.color.g = 0.0
        sphere_color.color.b = 0.9
        sphere_color.color.a = 1.0

        p = PlanningScene()
        p.is_diff = True
        p.object_colors.append(box_color)
        p.object_colors.append(sphere_color)
        self.scene_pub.publish(p)
        time.sleep(1)

        print(" ")
        print("============ Press `Enter` to move the arm ...")
        input()

        target_pose = PoseStamped()
        target_pose.header.frame_id = "base_link"
        target_pose.header.stamp = self.get_clock().now().to_msg()
        target_pose.pose.position.x = 0.25
        target_pose.pose.position.y = -0.4
        target_pose.pose.position.z = 0.25

        quaternion = quaternion_from_euler(0, 0, -pi / 4)
        self.get_logger().info("Quaternion is : ")
        self.get_logger().info(str(quaternion))

        target_pose.pose.orientation.x = quaternion[0]
        target_pose.pose.orientation.y = quaternion[1]
        target_pose.pose.orientation.z = quaternion[2]
        target_pose.pose.orientation.w = quaternion[3]

        arm.set_start_state_to_current_state()

        end_effector_link = arm.get_end_effector_link()
        arm.set_pose_target(target_pose, end_effector_link)
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        arm.set_named_target('Down')
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        arm.set_named_target('Home')
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        print(" ")
        print("============ Press `Enter` to remove the obstacles and exit the program ...")
        input()

        self.remove_world_object(table_id)
        self.remove_world_object(sphere_id)
        self.remove_world_object(box_id)
        time.sleep(1)

        self.get_logger().info("Demo complete.")

    def add_box(self, object_id, pose_stamped, size):
        co = CollisionObject()
        co.id = object_id
        co.header.frame_id = pose_stamped.header.frame_id
        co.operation = CollisionObject.ADD

        primitive = SolidPrimitive()
        primitive.type = SolidPrimitive.BOX
        primitive.dimensions = size

        co.primitives = [primitive]
        co.primitive_poses = [pose_stamped.pose]

        self.planning_scene_monitor.process_collision_object(co)

    def add_sphere(self, object_id, pose_stamped, radius):
        co = CollisionObject()
        co.id = object_id
        co.header.frame_id = pose_stamped.header.frame_id
        co.operation = CollisionObject.ADD

        primitive = SolidPrimitive()
        primitive.type = SolidPrimitive.SPHERE
        primitive.dimensions = [radius]

        co.primitives = [primitive]
        co.primitive_poses = [pose_stamped.pose]

        self.planning_scene_monitor.process_collision_object(co)

    def remove_world_object(self, object_id):
        co = CollisionObject()
        co.id = object_id
        co.operation = CollisionObject.REMOVE
        self.planning_scene_monitor.process_collision_object(co)

    def wait_for_state_update(self, obstacle_name, timeout=4):
        start = self.get_clock().now()
        seconds = self.get_clock().now()

        while (seconds - start).nanoseconds / 1e9 < timeout and rclpy.ok():
            known_objects = self.planning_scene_monitor.get_known_object_names()
            is_known = obstacle_name in known_objects

            if is_known:
                return True

            time.sleep(0.1)
            seconds = self.get_clock().now()

        return False


def main(args=None):
    rclpy.init(args=args)
    node = MoveItObstaclesDemo()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
