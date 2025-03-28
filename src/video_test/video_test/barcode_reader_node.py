import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from pyzbar.pyzbar import decode
import cv2

class BarcodeReader(Node):
    def __init__(self):
        super().__init__('customer_publisher')
        self.publisher_ = self.create_publisher(String, 'customer_name', 10)
        self.timer = self.create_timer(0.033, self.publish_customer_name)
        self.customer_name = ""
        self.visitor = []
        self.customer = ["Lee", "Shin", "Bac"]
        self.c_num = ["001", "002", "003"]
        self.flag = False

        # cam open
        self.cap = cv2.VideoCapture('/dev/video2')

    def read_barcode(self) :
        ret, frame = self.cap.read()
        if ret :
            decoded_objects = decode(frame)

            for obj in decoded_objects :
                barcode_data = obj.data.decode('utf-8')
                try :
                    result = barcode_data.split("_")

                    # data
                    name = result[0]
                    num = result[1]

                    if name not in self.visitor :
                        
                        if name in self.customer :
                            print(f"visiter : {name}")
                            if name == "Lee" :
                                if num == "001" :
                                    self.flag = True
                            elif name == "Shin" :
                                if num == "002" :
                                    self.flag = True
                            elif name == "Bac" :
                                if num == "003" :
                                    self.flag = True
                            print(f"num : {num}")
                            print(self.flag)
                            # result of comparing customer number
                            if self.flag :
                                # flag check
                                self.visitor.append(name)
                                self.customer_name = name

                            # you can send name((str)) or num((str))

                        else :
                            print("You are not in list")

                        # you can send name((str)) or num((str))

                    elif name in self.visitor :
                        print("you aready in store")

                except :
                    print("Worng Barcord")
                    pass
        
        cv2. imshow("Barcode Scanner", frame)
        cv2.waitKey(1)



    def publish_customer_name(self):
        msg = String()
        self.read_barcode()
        if self.customer_name in self.visitor :
            msg.data = self.customer_name
            self.publisher_.publish(msg)
            self.get_logger().info(f'Published customer name: {msg.data}')
            
            #############################
            # reset customer_name, flag #
            #############################
            self.customer_name = ""
            self.flag = False

def main(args=None):
    rclpy.init(args=args)
    customer_publisher = BarcodeReader()
    rclpy.spin(customer_publisher)
    customer_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
