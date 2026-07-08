#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rclpy, sys
from rclpy.node import Node
import math, random
from std_msgs.msg import Int8, Empty
from geometry_msgs.msg import PoseStamped, Pose
from ar_track_alvar_msgs.msg import AlvarMarkers
from copy import deepcopy

try:
    import tf_transformations
    quaternion_from_euler = tf_transformations.quaternion_from_euler
    euler_from_quaternion = tf_transformations.euler_from_quaternion
except ImportError:
    from tf.transformations import quaternion_from_euler, euler_from_quaternion

GROUP_NAME_ARM = 'xarm'
GROUP_NAME_GRIPPER = 'gripper'
GRIPPER_FRAME = 'gripper_centor_link'
GRIPPER_OPEN = [0.68, 0.68]
GRIPPER_GRASP = [0.25, 0.25]
GRIPPER_CLOSED = [0.0, 0.0]
GRIPPER_JOINT_NAMES = ['gripper_1_joint', 'gripper_2_joint']
GRIPPER_EFFORT = [1.0, 1.0]
REFERENCE_FRAME = 'base_link'


class ARTrackAndPick(Node):
    def __init__(self):
        super().__init__('cycle_vision_pickup')

        self.subscription = self.create_subscription(
            AlvarMarkers,
            'ar_pose_marker',
            self.get_tags,
            10)

        self.tag_result = AlvarMarkers()
        self.target_ids = []

        self.create_subscription(
            Int8,
            '/demo/cycle_pick',
            self.cycle_pick,
            10)

        self.gripper_pose_pub = self.create_publisher(PoseStamped, 'gripper_pose', 10)

        self.get_logger().warn('MoveIt functionality requires moveit_py and PlanningSceneInterface bindings')
        self.get_logger().warn('/demo/pickup_AR service is not active — MoveIt bridge not available')

        self.get_logger().info('Cycle Pick and Place demo is ready.')

    def cycle_pick(self, msg):
        for i in range(0, msg.data):
            self.get_logger().warn('pickup_use_AR requires MoveIt bridge — skipping')
            continue
        self.get_logger().info('cycle pick and place done !!!')

    def get_tags(self, msg):
        self.tag_result = msg

    def pickup_use_AR(self):
        if not hasattr(self, 'xarm'):
            self.get_logger().error('MoveIt group not initialized')
            return False

        n = len(self.tag_result.markers)
        if n == 0:
            self.get_logger().warn('No target found!!!')
            return False

        self.xarm.set_support_surface_name(self.table_id)

        tag_pose = PoseStamped()
        target_poses = []
        yaw_offset = []
        target_size = [0.065, 0.065, 0.065]

        for tag in self.tag_result.markers:
            tag.pose.header.frame_id = REFERENCE_FRAME
            self.target_ids.append(deepcopy(str(tag.id)))
            target_poses.append(deepcopy(tag.pose))
            tag.pose.pose.position.z = 0.035
            rpy_euler = euler_from_quaternion([
                tag.pose.pose.orientation.x, tag.pose.pose.orientation.y,
                tag.pose.pose.orientation.z, tag.pose.pose.orientation.w])
            yaw = math.atan(tag.pose.pose.position.y / tag.pose.pose.position.x)
            yaw_offset.append(deepcopy(rpy_euler[2] - yaw))
            q = quaternion_from_euler(0, 0, rpy_euler[2])
            tag.pose.pose.orientation.x = q[0]
            tag.pose.pose.orientation.y = q[1]
            tag.pose.pose.orientation.z = q[2]
            tag.pose.pose.orientation.w = q[3]

        place_pose = PoseStamped()
        place_pose.header.frame_id = REFERENCE_FRAME
        place_pose.pose.position.x = random.randint(27, 33) / 100.0
        place_pose.pose.position.y = random.randint(-12, 12) / 100.0
        place_pose.pose.position.z = 0.04

        for i in range(len(target_poses)):
            place_yaw = math.atan(place_pose.pose.position.y / place_pose.pose.position.x)
            q = quaternion_from_euler(0, 0, place_yaw + yaw_offset[i])
            place_pose.pose.orientation.x = q[0]
            place_pose.pose.orientation.y = q[1]
            place_pose.pose.orientation.z = q[2]
            place_pose.pose.orientation.w = q[3]
            self.get_logger().info('Start pick and place ...... ')
            place_pose.pose.position.z += 0.07
            continue

        return True


def main(args=None):
    rclpy.init(args=args)
    node = ARTrackAndPick()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()