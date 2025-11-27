import roslibpy
import math
import time

ROS_PC_IP = 'ROS_PC_IP'  # ROS PC IP 주소
ros = roslibpy.Ros(host='192.168.0.3', port=9090)
ros.run()

# 거북이 제어 토픽
cmd_pub = roslibpy.Topic(ros, '/turtle1/cmd_vel', 'geometry_msgs/Twist')

# Lidar 구독
lidar_sub = roslibpy.Topic(ros, '/lidar_scan', 'sensor_msgs/LaserScan')

def lidar_callback(msg):
    ranges = msg['ranges']
    min_distance = min(ranges)  # 가장 가까운 장애물
    min_index = ranges.index(min_distance)

    twist = roslibpy.Message({
        'linear': {'x': 0.5, 'y': 0.0, 'z': 0.0},
        'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}
    })

    # 장애물이 앞에 가까우면 회피
    front_angle_range = 10  # 앞쪽 +-10도 체크
    front_ranges = ranges[:front_angle_range] + ranges[-front_angle_range:]
    if min(front_ranges) < 0.5:  # 0.5m 이내 장애물
        twist['linear']['x'] = 0.2
        if min_index < len(ranges)//2:
            twist['angular']['z'] = -0.5  # 오른쪽 회피
        else:
            twist['angular']['z'] = 0.5   # 왼쪽 회피

    cmd_pub.publish(twist)
    print(f'Published Twist -> linear:{twist["linear"]["x"]}, angular:{twist["angular"]["z"]}')

lidar_sub.subscribe(lidar_callback)

try:
    while True:
        time.sleep(0.1)
except KeyboardInterrupt:
    cmd_pub.unadvertise()
    lidar_sub.unsubscribe()
    ros.terminate()
