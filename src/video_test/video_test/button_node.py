# video_test/qt2_topic.py
import sys
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import *
import threading

##### ROS2 퍼블리셔 노드 클래스
class ROS2Publisher(Node):
    def __init__(self):
        super().__init__('amr_command_publisher')
        self.publisher_ = self.create_publisher(String, 'amr_command', 10)
        self.get_logger().info('ROS2 Publisher Node Initialized')

    def send_command(self, command: str):
        """AMR 명령 퍼블리시"""
        msg = String()
        msg.data = command
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published Command: {command}')


##### 메인윈도우
class Mainwindow(QMainWindow):
    def __init__(self, ros_node, parent=None):
        super(Mainwindow, self).__init__(parent)
        self.ros_node = ros_node  # ROS2 퍼블리셔 노드 참조

        ##### 메인화면 꾸미기 함수 실행
        self.initUi()

        ##### 위젯클래스 메인윈도우의 센터에 셋팅
        self.mywidget = Widgets(self, ros_node)
        self.setCentralWidget(self.mywidget)

    ##### 메인화면 꾸미기
    def initUi(self):
        self.setWindowTitle("복귀 실행창")
        self.setGeometry(300, 300, 400, 300)  # 창 크기 조정


##### 위젯영역
class Widgets(QWidget):
    def __init__(self, parent, ros_node):
        super(Widgets, self).__init__(parent)
        self.ros_node = ros_node  # ROS2 퍼블리셔 노드 참조

        ##### 메시지 표시용 QLabel 추가
        self.message_label = QLabel("", self)  # 초기 메시지 빈 상태
        self.message_label.setAlignment(Qt.AlignCenter)  # 가운데 정렬

        ##### 위젯 함수 실행
        self.initWidget()

    ##### 위젯셋팅
    def initWidget(self):
        ##### 위젯모음
        label = QLabel("카트 사용 완료 시 눌러주세요.", self)
        label.setAlignment(Qt.AlignCenter)  # 라벨을 가운데 정렬

        button1 = QPushButton('HOME', self)  # 버튼의 텍스트를 'HOME'으로 설정
        button1.setFixedSize(100, 100)  # 버튼 크기를 100x100으로 설정
        button1.setStyleSheet("""
            QPushButton {
                border: 2px solid #000000;  /* 검정 테두리 */
                border-radius: 50px;       /* 반지름을 크기의 절반으로 설정 */
                background-color: #FFFFFF; /* 흰 배경 */
                color: #800080;            /* 텍스트 색상 (진한 보라색) */
                font-weight: bold;         /* 텍스트 굵게 */
            }
            QPushButton:hover {
                background-color: #DDA0DD; /* 호버 시 밝은 보라색 */
            }
            QPushButton:pressed {
                background-color: #800080; /* 클릭 시 진한 보라색 */
                color: #FFFFFF;            /* 클릭 시 텍스트 색상 흰색 */
            }
        """)

        # 글씨 크기 설정
        font = QFont()
        font.setPointSize(16)  # 글씨 크기를 16pt로 설정
        label.setFont(font)

        ##### 버튼 클릭 시그널 연결
        button1.clicked.connect(self.on_button1_clicked)

        ##### 메시지 출력 QLabel 스타일
        message_font = QFont()
        message_font.setPointSize(12)  # 메시지 글씨 크기 설정
        self.message_label.setFont(message_font)
        self.message_label.setStyleSheet("color: blue;")  # 글씨 색상 설정

        ##### 레이아웃
        boxlayout = QVBoxLayout(self)
        boxlayout.addStretch()              # 위쪽에 빈 공간 추가
        boxlayout.addWidget(label)
        boxlayout.addWidget(button1, alignment=Qt.AlignCenter)  # 버튼 가운데 정렬
        boxlayout.addWidget(self.message_label)  # 메시지 표시 라벨 추가
        boxlayout.addStretch()              # 아래쪽에 빈 공간 추가

        self.setLayout(boxlayout)

    ##### 첫 번째 버튼 클릭 시 동작하는 슬롯
    def on_button1_clicked(self):
        self.message_label.setText("카트가 충전 스테이션으로 복귀합니다.")  # 메시지 표시
        self.ros_node.send_command("stop")  # ROS2 퍼블리셔로 명령 전송


def ros_spin(ros_node):
    rclpy.spin(ros_node)


def main():
    rclpy.init()  # ROS2 초기화
    ros_node = ROS2Publisher()  # ROS2 퍼블리셔 노드 생성

    # ROS2 spin을 별도의 스레드에서 실행
    ros_thread = threading.Thread(target=ros_spin, args=(ros_node,))
    ros_thread.daemon = True
    ros_thread.start()

    # PyQt5 애플리케이션 실행
    app = QApplication(sys.argv)
    mywindow = Mainwindow(ros_node)
    mywindow.show()

    try:
        app.exec_()
    finally:
        ros_node.destroy_node()
        rclpy.shutdown()  # ROS2 종료
