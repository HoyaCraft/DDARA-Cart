# not use

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CompressedImage
import numpy as np
import cv2
from cv_bridge import CvBridge
from flask import Flask, render_template, Response
import threading
import os

# Flask 웹 서버 초기화
app = Flask(__name__, template_folder='/home/shin/test_ws/src/video_test/video_test/templates')

class ImageDisplayNode(Node):
    def __init__(self):
        super().__init__('image_display_node')

        # Create a subscription to the detected image topic
        self.image_subscription = self.create_subscription(
            CompressedImage,
            '/detected_image/compressed',
            self.image_callback,
            10
        )

        self.bridge = CvBridge()

        # Variable to store the latest frame
        self.latest_frame = None

    def image_callback(self, msg):
        self.get_logger().info('Received detected image')

        # Convert compressed image to numpy array
        np_arr = np.frombuffer(msg.data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        # Store the frame for later use
        self.latest_frame = frame

    def get_latest_frame(self):
        return self.latest_frame

# Flask route to render the HTML page
@app.route('/')
def index():
    return render_template('index.html')

# Flask route to serve video feed
def generate_video():
    while True:
        if image_display_node.get_latest_frame() is not None:
            frame = image_display_node.get_latest_frame()

            ret, jpeg = cv2.imencode('.jpg', frame)

            if ret:
                # Yield the JPEG frame as a byte stream to be displayed
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n\r\n')

# Flask route to stream video feed
@app.route('/video_feed')
def video_feed():
    return Response(generate_video(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

def start_flask():
    app.run(host='0.0.0.0', port=5000, threaded=True)

def main(args=None):
    rclpy.init(args=args)

    # Initialize the ROS node
    global image_display_node
    image_display_node = ImageDisplayNode()

    # Start the Flask web server in a separate thread
    flask_thread = threading.Thread(target=start_flask)
    flask_thread.daemon = True
    flask_thread.start()

    try:
        rclpy.spin(image_display_node)
    except KeyboardInterrupt:
        pass
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()
