#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rclpy
from rclpy.node import Node
import sys
import cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import numpy as np


class CvBridgeDemo(Node):
    def __init__(self):
        super().__init__('cv_bridge_demo')

        self.bridge = CvBridge()

        self.image_pub = self.create_publisher(Image, 'image_show', 10)

        self.image_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.image_callback,
            10)
        self.get_logger().info('Waiting for image topics...')

    def image_callback(self, data):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(data, 'bgr8')
        except CvBridgeError as e:
            self.get_logger().error(str(e))
            return

        (rows, cols, channels) = cv_image.shape

        if cols > 120 and rows > 130:
            color = (0, 140, 255)
            thickness = -1
            cv2.rectangle(cv_image, (30, 30), (90, 100), color, thickness)

        cv2.imshow('Image window', cv_image)
        cv2.waitKey(3)

        try:
            self.image_pub.publish(self.bridge.cv2_to_imgmsg(cv_image, 'bgr8'))
        except CvBridgeError as e:
            self.get_logger().error(str(e))


def main(args=None):
    rclpy.init(args=args)
    node = CvBridgeDemo()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Shutting down vision node.')
        cv2.destroyAllWindows()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()