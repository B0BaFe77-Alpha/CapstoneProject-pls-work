
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import xarm
try:
 arm = xarm.Controller('USB')
 print ("xArm connected successfully")
except:
 raise Exception("xArm not connected please check the connection of the arm")

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('student_subscriber')
        

        self.xServo = 6
        self.yServo = 4

        self.subscription = self.create_subscription(
            String,
            'target_xy',
            self.listener_callback,
            10)
        
        self.messageNum = 0

    def listener_callback(self, msg):
        """
        Callback function for the subscriber. It receives a message of type String and extracts the x and y coordinates from it. It then calculates the corresponding servo positions and sends them to the xArm controller.
        args:
            msg (String): The message received from the 'target_xy' topic, containing the x and y coordinates in the format "x:<value>,y:<value>".
        returns:
            None
        
        raises:
            Exception: If the xArm controller is not connected.
        """
        self.messageNum += 1

        x = int(msg.data.split(",")[0].split(":")[1])
        y = int(msg.data.split(",")[1].split(":")[1])

        xPosition = int((x / 800) * 1000)
        yPosition = int(1000 - (y / 600) * 1000)

        arm.setPosition(
            [[self.xServo, xPosition], [self.yServo, yPosition]],
            duration=500,
            wait=False
        )

        self.get_logger().info(
            f'X: {x} | Y: {y} | '
            f'Servo 6: {xPosition} | Servo 4: {yPosition} | '
            f'Message: {self.messageNum}'
        )
        print(f'X: {x} | Y: {y} | '
              f'Servo 6: {xPosition} | Servo 4: {yPosition} | '
              f'Message: {self.messageNum}')


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    try:
        rclpy.spin(minimal_subscriber)

    except KeyboardInterrupt:
        pass

    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
