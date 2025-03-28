import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CompressedImage
import cv2
from cv_bridge import CvBridge

class CameraPublisher(Node):
    def __init__(self):
        super().__init__('camera_publisher')

        # 퍼블리셔 초기화
        self.publisher_ = self.create_publisher(Image, 'camera_image', 10)
        self.compressed_publisher_ = self.create_publisher(CompressedImage, 'camera_image/compressed', 10)

        timer_period = 0.03  # Publish at 30 Hz
        self.timer = self.create_timer(timer_period, self.publish_image)

        # 카메라 열기
        self.cap = cv2.VideoCapture('/dev/video0')  # Use the default camera (change the index if needed)
        self.bridge = CvBridge()

        if not self.cap.isOpened():
            self.get_logger().error('Failed to open camera')
            raise RuntimeError('Camera not accessible')

    def publish_image(self):
        ret, frame = self.cap.read()
        if ret:
            # OpenCV 이미지 (BGR)를 ROS 이미지 메시지로 변환
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            self.publisher_.publish(msg)
            self.get_logger().info('Published image')

            # 이미지 압축
            _, compressed_frame = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 40])
            compressed_img_msg = CompressedImage()
            compressed_img_msg.header.stamp = self.get_clock().now().to_msg()
            compressed_img_msg.format = "jpg"
            compressed_img_msg.data = compressed_frame.tobytes()

            # 압축된 이미지 퍼블리시
            self.compressed_publisher_.publish(compressed_img_msg)

        else:
            self.get_logger().warn('Failed to capture image')

    def destroy_node(self):
        self.cap.release()  # 카메라 해제
        super().destroy_node()

def main(args=None):
    print(cv2.__version__)
    rclpy.init(args=args)
    camera_publisher = CameraPublisher()

    try:
        rclpy.spin(camera_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        camera_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
