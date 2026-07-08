#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import yaml
import threading

import rclpy
from rclpy.node import Node
import tf2_ros
import geometry_msgs.msg


class PubBaseCameraTF(Node):
    def __init__(self):
        super().__init__('pub_camera_TF')

        self.declare_parameter('X_offset', 0.0)
        self.declare_parameter('Y_offset', 0.0)
        self.declare_parameter('Z_offset', 0.0)
        self.declare_parameter('calibration_file', '')
        self.declare_parameter('inverse', False)
        self.declare_parameter('eye_on_hand', True)
        self.declare_parameter('robot_effector_frame', '')
        self.declare_parameter('robot_base_frame', '')
        self.declare_parameter('tracking_base_frame', '')

        self.X_offset = self.get_parameter('X_offset').value
        self.Y_offset = self.get_parameter('Y_offset').value
        self.Z_offset = self.get_parameter('Z_offset').value

        calib = self.load_calibration()

        self.init_x = calib['transformation']['transform']['translation']['x']
        self.init_y = calib['transformation']['transform']['translation']['y']
        self.init_z = calib['transformation']['transform']['translation']['z']

        self.orig = calib['transformation']['header']['frame_id']
        self.dest = calib['transformation']['child_frame_id']

        self.t1 = threading.Thread(target=self.pub_TF, daemon=True)
        self.t1.start()

    def load_calibration(self):
        calib_file = self.get_parameter('calibration_file').value
        if calib_file and os.path.exists(calib_file):
            with open(calib_file, 'r') as f:
                return yaml.safe_load(f)

        self.get_logger().warn('No calibration file found, using default identity transform')
        return {
            'transformation': {
                'header': {'frame_id': 'base_link'},
                'child_frame_id': 'camera_link',
                'transform': {
                    'translation': {'x': 0.0, 'y': 0.0, 'z': 0.0},
                    'rotation': {'x': 0.0, 'y': 0.0, 'z': 0.0, 'w': 1.0},
                },
            },
        }

    def pub_TF(self):
        broadcaster = tf2_ros.StaticTransformBroadcaster(self)
        static_transformStamped = geometry_msgs.msg.TransformStamped()

        calib = self.load_calibration()
        t = calib['transformation']['transform']['translation']
        r = calib['transformation']['transform']['rotation']
        static_transformStamped.transform.translation.x = t['x']
        static_transformStamped.transform.translation.y = t['y']
        static_transformStamped.transform.translation.z = t['z']
        static_transformStamped.transform.rotation.x = r['x']
        static_transformStamped.transform.rotation.y = r['y']
        static_transformStamped.transform.rotation.z = r['z']
        static_transformStamped.transform.rotation.w = r['w']

        static_transformStamped.header.frame_id = self.orig
        static_transformStamped.child_frame_id = self.dest

        self.get_logger().info(str(calib['transformation']['transform']))

        rate = self.create_rate(50)
        while rclpy.ok():
            static_transformStamped.header.stamp = self.get_clock().now().to_msg()
            static_transformStamped.transform.translation.x = self.init_x + self.X_offset
            static_transformStamped.transform.translation.y = self.init_y + self.Y_offset
            static_transformStamped.transform.translation.z = self.init_z + self.Z_offset
            broadcaster.sendTransform(static_transformStamped)
            rate.sleep()


def main(args=None):
    rclpy.init(args=args)
    node = PubBaseCameraTF()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()