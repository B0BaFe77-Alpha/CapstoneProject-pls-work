import rclpy
import random
import pygame
from rclpy.node import Node
from std_msgs.msg import String
import xarm
# try:

    
# except Exception as e:
#     raise Exception("xArm not connected please check the connection of the arm")
class PyGamePublisher(Node):
    """ sets up a pygame window and publishes the x and y coordinates of mouse clicks to the 'target_xy' topic. The coordinates are displayed on the pygame window as well."""
    def __init__(self):
        super().__init__('student_publisher')

        pygame.init()

        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("PyGame getting X, Y")

        # Set background colour
        self.background_colour = (40, 40, 80)

        # Set up font
        self.font = pygame.font.SysFont(None, 36)

       

        self.publisher_ = self.create_publisher(String, 'target_xy', 10)

        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.coordinates = ""
        self.click_pos = None
        

    def timer_callback(self):
        """
        Timer callback function that handles pygame events, updates the display, and publishes mouse click coordinates to the 'target_xy' topic.
        args:
            None
        returns:
            the message for the x and y coordinates of the mouse click in the format "X: <value>, Y: <value>".  
        raises:
            None"""
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                rclpy.shutdown()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                self.click_pos = event.pos  
                print("X:", x, "Y:", y)

                # Update the coordinates displayed on screen
                self.coordinates = "X: {}, Y: {}".format(x, y)

                msg = String()
                msg.data = "X: {}, Y: {}".format(x, y)

                self.publisher_.publish(msg)

                self.get_logger().info('Publishing: "%s"' % msg.data)

        # Fill the background
        self.screen.fill(self.background_colour)

        

       
        if self.click_pos is not None:
            text = self.font.render(
                f"X: {self.click_pos[0]}, Y: {self.click_pos[1]}",
                True,
                (255, 255, 255)
            )
            
            text_rect = self.click_pos
            self.screen.blit(text, text_rect)
        pygame.display.flip()

def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = PyGamePublisher()

    rclpy.spin(minimal_publisher)

    minimal_publisher.destroy_node()
    rclpy.shutdown()
    pygame.quit()


if __name__ == '__main__':
    main()
