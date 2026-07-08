#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import os
from math import sqrt, acos

import rclpy
from rclpy.node import Node
from moveit_py import MoveItPy
from geometry_msgs.msg import PoseStamped
from scipy.spatial.distance import euclidean
import tf2_ros
from tf2_geometry_msgs import do_transform_pose_stamped

GROUP_NAME_ARM = 'xarm'
REFERENCE_FRAME = 'base_link'


class ArmTracker(Node):
    def __init__(self):
        super().__init__('arm_tracker')

        self.max_target_dist = 1.2
        self.last_target_threshold = 0.01
        self.target_ee_threshold = 0.01

        self.moveit = MoveItPy(node=self)
        self.xarm = self.moveit.get_planning_component(GROUP_NAME_ARM)

        self.reference_frame = REFERENCE_FRAME

        self.last_target_pose = PoseStamped()

        self.xarm.set_pose_reference_frame(self.reference_frame)

        self.xarm.allow_replanning(False)

        self.ee_link = self.xarm.get_end_effector_link()

        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)

        time.sleep(1)

        self.target = None

        self.target_subscriber = self.create_subscription(
            PoseStamped,
            '/target_pose',
            self.update_target_pose,
            1)

        self.get_logger().info("Ready for action!")

        self.create_timer(0.5, self.control_loop)

    def update_target_pose(self, target):
        self.target = target

    def control_loop(self):
        if self.target is None:
            return

        target = self.target

        try:
            transform = self.tf_buffer.lookup_transform(
                'base_link',
                target.header.frame_id,
                rclpy.time.Time())
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException,
                tf2_ros.ExtrapolationException):
            self.get_logger().warn("TF lookup failed")
            return

        target_arm = do_transform_pose_stamped(target, transform)

        p0 = [target_arm.pose.position.x, target_arm.pose.position.y,
              target_arm.pose.position.z]

        dist_target_base = euclidean(p0, [0, 0, 0])

        if dist_target_base > self.max_target_dist:
            self.get_logger().info("Target is too far away")
            self.xarm.set_named_target('Home')
            plan_result = self.xarm.plan()
            if plan_result:
                self.xarm.execute(plan_result.trajectory)
            time.sleep(1)
            return

        try:
            transform_base = self.tf_buffer.lookup_transform(
                self.reference_frame,
                target.header.frame_id,
                rclpy.time.Time())
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException,
                tf2_ros.ExtrapolationException):
            self.get_logger().warn("TF lookup to reference frame failed")
            return

        target_base = do_transform_pose_stamped(target, transform_base)

        p1 = [target_base.pose.position.x, target_base.pose.position.y,
              target_base.pose.position.z]
        p2 = [self.last_target_pose.pose.position.x,
              self.last_target_pose.pose.position.y,
              self.last_target_pose.pose.position.z]

        dist_last_target = euclidean(p1, p2)

        if dist_last_target < self.last_target_threshold:
            self.get_logger().info("Still close to last target")
            return

        ee_pose = self.xarm.get_current_pose(self.ee_link)

        p3 = [ee_pose.pose.position.x, ee_pose.pose.position.y,
              ee_pose.pose.position.z]

        dist_target = euclidean(p1, p3)

        if dist_target < self.target_ee_threshold:
            self.get_logger().info("Already close enough to target")
            return

        try:
            target_arm.pose.position.x -= 0.12
        except Exception:
            time.sleep(1)
            self.get_logger().info("Exception!")
            return

        target_ee = target_arm
        target_ee.pose.orientation.x = 0.0
        target_ee.pose.orientation.y = 0.0
        target_ee.pose.orientation.z = 0.0
        target_ee.pose.orientation.w = 1.0

        self.xarm.set_start_state_to_current_state()

        self.xarm.set_pose_target(target_ee, self.ee_link)

        plan_result = self.xarm.plan()
        if plan_result:
            self.xarm.execute(plan_result.trajectory)
            self.last_target_pose = target

    def shutdown(self):
        self.destroy_subscription(self.target_subscriber)

        self.xarm.stop()

        self.xarm.set_named_target('Home')
        plan_result = self.xarm.plan()
        if plan_result:
            self.xarm.execute(plan_result.trajectory)

        self.get_logger().info("Arm tracker node terminated.")


def main(args=None):
    rclpy.init(args=args)
    node = ArmTracker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.shutdown()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
