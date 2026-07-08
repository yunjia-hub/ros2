#!/usr/bin/env python3
#coding=utf-8

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from ar_track_alvar_msgs.msg import AlvarMarkers
from xarm_vision_ros2.srv import GetTagPose


class TagsPose(Node):
    def __init__(self):
        super().__init__('ar_tags_pose')

        self.subscription = self.create_subscription(
            AlvarMarkers,
            'ar_pose_marker',
            self.get_tags,
            10)

        self.pick_place_srv = self.create_service(
            GetTagPose,
            '/get_tag_pose',
            self.call_tag_pose)

        self.tag_result = AlvarMarkers()

        self.get_logger().info('starting ...')

    def call_tag_pose(self, request, response):
        n = len(self.tag_result.markers)
        if n == 0:
            response.success = False
            response.target_pose = PoseStamped()
            return response

        for tag in self.tag_result.markers:
            if request.id != tag.id:
                continue
            tag_pose = tag.pose
            tag_pose.header.stamp = self.get_clock().now().to_msg()
            tag_pose.header.frame_id = self.tag_result.markers[0].header.frame_id
            response.success = True
            response.target_pose = tag_pose
            return response

        response.success = False
        response.target_pose = PoseStamped()
        return response

    def get_tags(self, msg):
        self.tag_result = msg


def main(args=None):
    rclpy.init(args=args)
    node = TagsPose()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('AR Tag Tracker node terminated.')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()