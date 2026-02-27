import threading
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rclpy.exceptions import ROSInterruptException
import signal


class SquareWalker(Node):
    def __init__(self):
        super().__init__('firstwalker')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.rate = self.create_rate(10)  # 10 Hz

    def walk(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.2  # Forward with 0.2 m/s

        for _ in range(60):  # Stop for a brief moment
            self.publisher.publish(desired_velocity)
            self.rate.sleep()
            
    def turn(self):
        desired_velocity = Twist()
        desired_velocity.angular.z = 0.5  # Forward with 0.2 m/s

        for _ in range(30):  # Stop for a brief moment
            self.publisher.publish(desired_velocity)
            self.rate.sleep()

    def stop(self):
        desired_velocity = Twist()
        self.publisher.publish(desired_velocity)

def main():
    def signal_handler(sig, frame):
        square_walker.stop()
        rclpy.shutdown()

    rclpy.init(args=None)
    square_walker = SquareWalker()

    signal.signal(signal.SIGINT, signal_handler)
    thread = threading.Thread(target=rclpy.spin, args=(square_walker,), daemon=True)
    thread.start()

    try:
        while rclpy.ok():
            square_walker.walk()
            square_walker.turn()
    except ROSInterruptException:
        pass


if __name__ == "__main__":
    main()


