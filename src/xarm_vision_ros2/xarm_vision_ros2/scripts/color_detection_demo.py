#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rclpy
from rclpy.node import Node
import sys
import cv2
import os
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import numpy as np
import time


class ColorDetectionDemo(Node):
    def __init__(self):
        super().__init__('color_detection_demo')

        self.declare_parameter('H_min', 38)
        self.declare_parameter('H_max', 57)
        self.declare_parameter('S_min', 36)
        self.declare_parameter('S_max', 208)
        self.declare_parameter('V_min', 113)
        self.declare_parameter('V_max', 255)

        self.H_min = self.get_parameter('H_min').value
        self.H_max = self.get_parameter('H_max').value
        self.S_min = self.get_parameter('S_min').value
        self.S_max = self.get_parameter('S_max').value
        self.V_min = self.get_parameter('V_min').value
        self.V_max = self.get_parameter('V_max').value

        self.bridge = CvBridge()

        self.image_pub = self.create_publisher(Image, 'color_test_result', 10)

        self.image_sub = self.create_subscription(
            Image,
            '/camera/color/image_raw',
            self.image_callback,
            10)

    def image_callback(self, data):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(data, 'bgr8')
        except CvBridgeError as e:
            self.get_logger().error(str(e))
            return
        self.color_detection(cv_image)

    def color_detection(self, cv_image):
        cv_image_blurred = cv2.GaussianBlur(cv_image, (7, 7), 0)

        cv_image_HSV = cv2.cvtColor(cv_image_blurred, cv2.COLOR_BGR2HSV)

        colorLow = np.array([self.H_min, self.S_min, self.V_min])
        colorHigh = np.array([self.H_max, self.S_max, self.V_max])

        mask = cv2.inRange(cv_image_HSV, colorLow, colorHigh)

        kernal = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernal)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernal)

        cv2.namedWindow('Mask', cv2.WINDOW_NORMAL)
        cv2.moveWindow('Mask', 30, 30)
        cv2.imshow('Mask', mask)
        cv2.waitKey(3)

        color_test_result = cv2.bitwise_and(cv_image, cv_image, mask=mask)

        cv2.namedWindow('ColorTest', cv2.WINDOW_NORMAL)
        cv2.moveWindow('ColorTest', 30, 600)
        cv2.imshow('ColorTest', color_test_result)
        cv2.waitKey(3)

        result = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        if len(result) == 3:
            _, contours, _ = result
        else:
            contours, _ = result
        cv2.drawContours(cv_image, contours, -1, (0, 0, 255), 3)

        for c in contours:
            rect = cv2.minAreaRect(c)
            box = cv2.boxPoints(rect)
            box = np.int0(box)
            cv2.drawContours(cv_image, [box], 0, (255, 0, 0), 3)
            cv2.circle(cv_image, (int(rect[0][0]), int(rect[0][1])), 3, (255, 0, 0), -1)

        try:
            self.image_pub.publish(self.bridge.cv2_to_imgmsg(cv_image, 'bgr8'))
        except CvBridgeError as e:
            self.get_logger().error(str(e))


def main(args=None):
    rclpy.init(args=args)
    node = ColorDetectionDemo()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        cv2.destroyAllWindows()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()