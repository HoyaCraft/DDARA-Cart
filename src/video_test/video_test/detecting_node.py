import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CompressedImage
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2
import matplotlib.pyplot as plt
import numpy as np
from ultralytics import YOLO
from geometry_msgs.msg import Twist

class CameraSubscriber(Node):
    def __init__(self):
        super().__init__('camera_subscriber')

        # Subscribe to compressed image messages
        self.image_subscription = self.create_subscription(
            CompressedImage,
            'camera_image/compressed',
            self.image_callback,
            10
        )
        
        # Subscribe to 'amr_command' topic for String messages
        self.amr_command_subscription = self.create_subscription(
            String,
            '/turtlebot3/command',
            self.amr_command_callback,
            10
        )


        # Subscribe to string messages for customer name
        self.customer_subscription = self.create_subscription(
            String,
            'customer_name',
            self.customer_callback,
            10
        )
        
        # if you want test in turtlesim_node change path to
        # /turtle1/cmd_vel

        self.publisher_ = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.timer = self.create_timer(0.02, self.send_velocity_command) 
        self.bridge = CvBridge()
        self.model = YOLO("/home/shin/models/LSBD.pt")
        self.customer = ""

        # pixel data
        self.x_cen = 0
        self.y_pix = 0
        self.stop_flag = False

    def amr_command_callback(self, msg):
        # 수신한 명령 출력
        self.get_logger().info(f'Received AMR command: {msg.data}')

        # 예시: 수신한 명령에 따른 동작 처리
        if msg.data == "stop":
            self.stop_flag = True

    def send_velocity_command(self):
        # Create a Twist message
        twist = Twist()
        if not self.stop_flag :
            if self.customer:
                #norm 355
                if self.x_cen > 360:
                    twist.angular.z = -0.8*(self.x_cen-360)/280  # 오른쪽 회전
                    twist.linear.x = 0.0  # 직선 속도 0으로 설정
                    if self.y_pix < 360 :
                        twist.linear.x=self.distance_x()
                        #twist.linear.x = 0.1*(314-self.y_pix)/314
                    self.get_logger().info("Turning right")

                elif self.x_cen < 280:
                    twist.angular.z = 0.8*(280-self.x_cen)/280  # 왼쪽 회전
                    twist.linear.x = 0.0  # 직선 속도 0으로 설정
                    if self.y_pix < 360 :
                        twist.linear.x=self.distance_x()
                        #twist.linear.x = 0.1*(314-self.y_pix)/314
                    self.get_logger().info("Turning left")

                else:
                    twist.angular.z = 0.0  # 회전 0
                    self.get_logger().info("Moving straight")

                    if self.y_pix < 360:
                        twist.linear.x=self.distance_x()
                        #twist.linear.x = 0.15  # 직선 이동
                        self.get_logger().info("Moving forward")

                    elif self.y_pix > 400 :
                        twist.linear.x = -0.05
                        self.get_logger().info("Back forward")

                    else:
                        twist.linear.x = 0.0  # 정지
                        self.get_logger().info("Stopping")


            self.publisher_.publish(twist)
            self.get_logger().info(f"Published velocity: linear.x={twist.linear.x}, angular.z={twist.angular.z}")
        else :
            print("Stop")


    # x line velocity
    def distance_x(self) :
        x_vel = 0.15*(360-self.y_pix)/360
        return x_vel

    def customer_callback(self, msg):
        self.customer = msg.data
        self.get_logger().info(f'Updated customer name to: {self.customer}')

    def center_point(self, x1, y1, x2, y2):
        cir_cen_x = int((x2 + x1) / 2)
        cir_bot_y = int(y2)
        return cir_cen_x, cir_bot_y

    def image_callback(self, msg):
        #self.get_logger().info('Received compressed image')

        np_arr = np.frombuffer(msg.data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        results = self.model(frame)
        if self.customer :
            for result in results:
                for box in result.boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    conf = box.conf[0]
                    cls = box.cls[0]
                    label = f"{self.model.names[int(cls)]} {conf:.2f}"
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

                    if self.model.names[int(cls)] == self.customer and conf >= 0.85:
                        self.x_cen, self.y_pix = self.center_point(x1, y1, x2, y2)
                        cv2.circle(frame, (self.x_cen, self.y_pix), 5, (0, 255, 0), 10)

                        cv2.putText(
                            frame,
                            label,
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1.0,
                            (0, 255, 0),
                            2,
                        )

        plt.clf()
        result = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        plt.imshow(result)
        plt.axis("off")
        plt.pause(0.0001)

def main(args=None):
    rclpy.init(args=args)
    camera_subscriber = CameraSubscriber()

    try:
        rclpy.spin(camera_subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()  # Close OpenCV windows
        rclpy.shutdown()

if __name__ == '__main__':
    main()
