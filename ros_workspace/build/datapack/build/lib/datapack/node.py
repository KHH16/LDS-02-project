#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math
import random

class MockLidarPublisher(Node):
    def __init__(self):
        super().__init__('mock_lidar_publisher')
        self.publisher_ = self.create_publisher(LaserScan, 'lidar_scan', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

        # Lidar 설정
        self.angle_min_deg = 0
        self.angle_max_deg = 359
        self.angle_increment_deg = 1
        self.num_points = int((self.angle_max_deg - self.angle_min_deg) / self.angle_increment_deg) + 1
        self.range_min = 0.12
        self.range_max = 3.5

    def timer_callback(self):
        ranges = [random.uniform(self.range_min, self.range_max) for _ in range(self.num_points)]

        scan_msg = LaserScan()
        scan_msg.header.stamp = self.get_clock().now().to_msg()
        scan_msg.header.frame_id = 'lidar_frame'
        scan_msg.angle_min = math.radians(self.angle_min_deg)
        scan_msg.angle_max = math.radians(self.angle_max_deg)
        scan_msg.angle_increment = math.radians(self.angle_increment_deg)
        scan_msg.time_increment = 0.0
        scan_msg.scan_time = 2.0
        scan_msg.range_min = self.range_min
        scan_msg.range_max = self.range_max
        scan_msg.ranges = ranges
        scan_msg.intensities = [100.0 for _ in ranges]

        self.publisher_.publish(scan_msg)
        self.get_logger().info('Published mock Lidar data')

def main(args=None):
    rclpy.init(args=args)
    node = MockLidarPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
