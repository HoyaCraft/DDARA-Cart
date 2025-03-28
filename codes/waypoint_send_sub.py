import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped, Quaternion
from nav2_msgs.action import FollowWaypoints
import math


class WaypointNode(Node):
    def __init__(self):
        super().__init__('waypoint_subscriber_node')
        self.subscription = self.create_subscription(
            String,
            '/turtlebot3/command',
            self.waypoint_callback,
            10
        )
        self.action_client = ActionClient(self, FollowWaypoints, '/follow_waypoints')

    def waypoint_callback(self, msg):
        if msg.data == 'stop':
            self.get_logger().info("Received: stop")
            self.execute_waypoints()

    def euler_to_quaternion(self, roll, pitch, yaw):
        qx = math.sin(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2) - math.cos(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
        qy = math.cos(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2) + math.sin(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2)
        qz = math.cos(roll / 2) * math.cos(pitch / 2) * math.sin(yaw / 2) - math.sin(roll / 2) * math.sin(pitch / 2) * math.cos(yaw / 2)
        qw = math.cos(roll / 2) * math.cos(pitch / 2) * math.cos(yaw / 2) + math.sin(roll / 2) * math.sin(pitch / 2) * math.sin(yaw / 2)
        return Quaternion(x=qx, y=qy, z=qz, w=qw)

    def execute_waypoints(self):
        self.get_logger().info("Executing waypoints...")
        
        # 여덟 개의 웨이포인트 정의
        waypoints = []

        # 첫 번째 웨이포인트
        waypoint1 = PoseStamped()
        waypoint1.header.stamp.sec = 0
        waypoint1.header.stamp.nanosec = 0
        waypoint1.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint1.pose.position.x = 0.0
        waypoint1.pose.position.y = 0.0
        waypoint1.pose.position.z = 0.0

        waypoint1_yaw = 0.0  # Target orientation in radians
        waypoint1.pose.orientation = self.euler_to_quaternion(0, 0, waypoint1_yaw)
        
        # waypoint1.pose.orientation.x = 0.0
        # waypoint1.pose.orientation.y = 0.0
        # waypoint1.pose.orientation.z = -0.9999865408184966
        # waypoint1.pose.orientation.w = 0.005188273494832019
        waypoints.append(waypoint1)

        # 두 번째 웨이포인트
        waypoint2 = PoseStamped()
        waypoint2.header.stamp.sec = 0
        waypoint2.header.stamp.nanosec = 0
        waypoint2.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint2.pose.position.x = 0.35624730587005615
        waypoint2.pose.position.y = -0.02295286219187753
        waypoint2.pose.position.z = 0.0
        
        waypoint2_yaw = 0.0  # Target orientation in radians
        waypoint2.pose.orientation = self.euler_to_quaternion(0, 0, waypoint2_yaw)
        
        # waypoint2.pose.orientation.x = 0.0
        # waypoint2.pose.orientation.y = 0.0
        # waypoint2.pose.orientation.z = -0.9999330665398213
        # waypoint2.pose.orientation.w = 0.01156989370173046
        waypoints.append(waypoint2)

        # 세 번째 웨이포인트
        waypoint3 = PoseStamped()
        waypoint3.header.stamp.sec = 0
        waypoint3.header.stamp.nanosec = 0
        waypoint3.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint3.pose.position.x = 0.3438809004945321
        waypoint3.pose.position.y = -0.21331836910561558
        waypoint3.pose.position.z = 0.0
        
        waypoint3_yaw = 0.0  # Target orientation in radians
        waypoint3.pose.orientation = self.euler_to_quaternion(0, 0, waypoint3_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        waypoints.append(waypoint3)

        # 네 번째 웨이포인트
        waypoint4 = PoseStamped()
        waypoint4.header.stamp.sec = 0
        waypoint4.header.stamp.nanosec = 0
        waypoint4.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint4.pose.position.x = 0.29385437347658777
        waypoint4.pose.position.y = -0.6163258823720544
        waypoint4.pose.position.z = 0.0
        
        waypoint4_yaw = 0.0  # Target orientation in radians
        waypoint4.pose.orientation = self.euler_to_quaternion(0, 0, waypoint4_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        waypoints.append(waypoint4)

        # 다섯 번째 웨이포인트
        waypoint5 = PoseStamped()
        waypoint5.header.stamp.sec = 0
        waypoint5.header.stamp.nanosec = 0
        waypoint5.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint5.pose.position.x = -0.42425558048035616
        waypoint5.pose.position.y = -0.57020049608403
        waypoint5.pose.position.z = 0.0
        
        waypoint5_yaw = 0.0  # Target orientation in radians
        waypoint5.pose.orientation = self.euler_to_quaternion(0, 0, waypoint5_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        waypoints.append(waypoint5)

        # 여섯 번째 웨이포인트
        waypoint6 = PoseStamped()
        waypoint6.header.stamp.sec = 0
        waypoint6.header.stamp.nanosec = 0
        waypoint6.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint6.pose.position.x = -0.5285300463221251
        waypoint6.pose.position.y = -0.035468046256992146
        waypoint6.pose.position.z = 0.0
        
        waypoint6_yaw = 0.0  # Target orientation in radians
        waypoint6.pose.orientation = self.euler_to_quaternion(0, 0, waypoint6_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        waypoints.append(waypoint6)

        # 일곱 번째 웨이포인트
        #waypoint7 = PoseStamped()
        #waypoint7.header.stamp.sec = 0
        #waypoint7.header.stamp.nanosec = 0
        #waypoint7.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        #waypoint7.pose.position.x = -0.9707232928377134
        #waypoint7.pose.position.y = 0.04526175369500486
        #waypoint7.pose.position.z = 0.0
    
        #waypoint7_yaw = 0.0  # Target orientation in radians
        #waypoint7.pose.orientation = self.euler_to_quaternion(0, 0, waypoint7_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        #waypoints.append(waypoint7)

        # 여덟 번째 웨이포인트
        waypoint8 = PoseStamped()
        waypoint8.header.stamp.sec = 0
        waypoint8.header.stamp.nanosec = 0
        waypoint8.header.frame_id = "map"  # 프레임 ID를 설정 (예: "map")
        waypoint8.pose.position.x = -1.6170579937348208
        waypoint8.pose.position.y = 0.019817838341969474
        waypoint8.pose.position.z = 0.0
        
        waypoint8_yaw = 0.0  # Target orientation in radians
        waypoint8.pose.orientation = self.euler_to_quaternion(0, 0, waypoint8_yaw)
                
        # waypoint3.pose.orientation.x = 0.0
        # waypoint3.pose.orientation.y = 0.0
        # waypoint3.pose.orientation.z = -0.6938991006274311
        # waypoint3.pose.orientation.w = 0.7200722450896453
        waypoints.append(waypoint8)

        waypoints.reverse()

        goal_msg = FollowWaypoints.Goal()
        goal_msg.poses = waypoints

        self.action_client.wait_for_server()
        self.action_client.send_goal_async(goal_msg)

        self.get_logger().info("Waypoints sent to action server.")


def main(args=None):
    rclpy.init(args=args)
    waypoint_node = WaypointNode()

    try:
        rclpy.spin(waypoint_node)
    finally:
        waypoint_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
