#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
    pub_3d_target.py - Version 1.0 2014-01-02

    Publish a moving PoseStamped message and marker relative to a given reference frame.

    Created for the Pi Robot Project: http://www.pirobot.org
    Copyright (c) 2014 Patrick Goebel.  All rights reserved.
    This program is free software; you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation; either version 2 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details at:

    http://www.gnu.org/licenses/gpl.html
"""

import time
import math

import rclpy
from rclpy.node import Node
from rclpy.duration import Duration
from visualization_msgs.msg import Marker
from geometry_msgs.msg import PoseStamped


class Pub3DTarget(Node):
    def __init__(self):
        super().__init__('pub_3d_target')

        self.declare_parameter('rate', 20)
        self.declare_parameter('move_target_rate', 20)
        self.declare_parameter('speed', 1.5)
        self.declare_parameter('target_frame', 'base_link')
        self.declare_parameter('marker_scale', 0.1)
        self.declare_parameter('marker_lifetime', 0.0)
        self.declare_parameter('marker_ns', 'target_point')
        self.declare_parameter('marker_id', 0)
        self.declare_parameter('marker_color', [1.0, 1.0, 0.0, 0.8])

        rate = self.get_parameter('rate').value
        self.move_target_rate = self.get_parameter('move_target_rate').value
        self.speed = self.get_parameter('speed').value
        target_frame = self.get_parameter('target_frame').value

        self.r_move_target = 1.0 / self.move_target_rate

        self.tick = 1.0 / rate

        self.target_pub = self.create_publisher(PoseStamped, 'target_pose', 5)

        self.marker_pub = self.create_publisher(Marker, 'target_marker', 5)

        marker_scale = self.get_parameter('marker_scale').value
        marker_lifetime = self.get_parameter('marker_lifetime').value
        if marker_lifetime == 0.0:
            marker_lifetime = 1.0 / rate
        marker_ns = self.get_parameter('marker_ns').value
        marker_id = self.get_parameter('marker_id').value
        marker_color = self.get_parameter('marker_color').value

        marker = Marker()
        marker.ns = marker_ns
        marker.id = marker_id
        marker.type = Marker.SPHERE
        marker.action = Marker.ADD
        marker.lifetime = Duration(seconds=marker_lifetime).to_msg()
        marker.scale.x = marker_scale
        marker.scale.y = marker_scale
        marker.scale.z = marker_scale
        marker.color.r = marker_color[0]
        marker.color.g = marker_color[1]
        marker.color.b = marker_color[2]
        marker.color.a = marker_color[3]

        target = PoseStamped()
        target.header.frame_id = target_frame
        target.pose.orientation.x = 0.0
        target.pose.orientation.y = 0.0
        target.pose.orientation.z = 0.0
        target.pose.orientation.w = 1.0

        self.get_logger().info("Publishing target point on frame " + str(target_frame))

        period = 1.0 / rate
        self.create_timer(period, self.timer_callback)

        self.target = target
        self.marker = marker
        self.theta = 0.0
        self.timer_acc = 0.0

    def timer_callback(self):
        target = self.target
        marker = self.marker

        if self.timer_acc == 0.0 or self.timer_acc > self.r_move_target:
            self.timer_acc = 0.0
            target.pose.position.x = 0.42 + 0.1 * abs(math.cos(self.theta))
            target.pose.position.z = 0.42 + 0.13 * abs(math.cos(self.theta))
            self.theta += self.speed / self.move_target_rate

        now = self.get_clock().now().to_msg()

        target.header.stamp = now

        marker.header.stamp = now
        marker.header.frame_id = target.header.frame_id
        marker.pose.position = target.pose.position
        marker.id = 0

        self.target_pub.publish(target)
        self.marker_pub.publish(marker)

        self.timer_acc += self.tick


def main(args=None):
    rclpy.init(args=args)
    node = Pub3DTarget()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
