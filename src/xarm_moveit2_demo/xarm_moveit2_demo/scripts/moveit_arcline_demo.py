#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import math
import time
import numpy
from copy import deepcopy

import rclpy
from rclpy.node import Node
from moveit_py import MoveItPy
from moveit_py.planning import PlanningComponent
from geometry_msgs.msg import Pose, PoseStamped


class MoveItArclineDemo(Node):
    def __init__(self):
        super().__init__('moveit_arcline_demo')

        self.moveit = MoveItPy(node=self)
        arm = self.moveit.get_planning_component('xarm')

        arm.allow_replanning(True)

        reference_frame = 'base_link'
        arm.set_pose_reference_frame('base_link')

        arm.set_goal_position_tolerance(0.001)
        arm.set_goal_orientation_tolerance(0.001)

        arm.set_max_acceleration_scaling_factor(0.5)
        arm.set_max_velocity_scaling_factor(0.5)

        end_effector_link = arm.get_end_effector_link()

        arm.set_named_target('Home')
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        target_pose = PoseStamped()
        target_pose.header.frame_id = reference_frame
        target_pose.header.stamp = self.get_clock().now().to_msg()
        target_pose.pose.position.x = 0.4
        target_pose.pose.position.y = 0.0
        target_pose.pose.position.z = 0.45
        target_pose.pose.orientation.x = 0.0
        target_pose.pose.orientation.y = 0.0
        target_pose.pose.orientation.z = 0.0
        target_pose.pose.orientation.w = 1.0
        arm.set_pose_target(target_pose, end_effector_link)
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        waypoints = []

        centerA = target_pose.pose.position.y
        centerB = target_pose.pose.position.z
        radius = 0.1

        for th in numpy.arange(0, math.pi * 2, 0.015):
            target_pose.pose.position.y = centerA + radius * math.cos(th)
            target_pose.pose.position.z = centerB + radius * math.sin(th)
            wpose = deepcopy(target_pose.pose)
            waypoints.append(deepcopy(wpose))

        fraction = 0.0
        maxtries = 100
        attempts = 0

        arm.set_start_state_to_current_state()

        while fraction < 1.0 and attempts < maxtries:
            plan_result = arm.compute_cartesian_path(
                waypoints,
                0.01,
                0.0,
                True)

            if plan_result:
                fraction = plan_result.fraction
            else:
                fraction = 0.0

            attempts += 1

            if attempts % 100 == 0:
                self.get_logger().info("Still trying after " + str(attempts) + " attempts...")

        if fraction == 1.0:
            self.get_logger().info("Path computed successfully. Moving the arm.")
            arm.execute(plan_result.trajectory)
            self.get_logger().info("Path execution complete.")
        else:
            self.get_logger().info(
                "Path planning failed with only " + str(fraction)
                + " success after " + str(maxtries) + " attempts.")

        time.sleep(1)

        arm.set_named_target('Home')
        plan_result = arm.plan()
        if plan_result:
            arm.execute(plan_result.trajectory)
        time.sleep(1)

        self.get_logger().info("Demo complete.")


def main(args=None):
    rclpy.init(args=args)
    node = MoveItArclineDemo()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
