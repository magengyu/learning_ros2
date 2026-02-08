#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import termios
import tty

class TurtleBotKeyboard(Node):
    def __init__(self):
        super().__init__('turtlebot_keyboard')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.speed = 0.2
        self.turn = 0.5

    def get_key(self):
        tty.setraw(sys.stdin.fileno())
        key = sys.stdin.read(1)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, termios.tcgetattr(sys.stdin))
        return key

    def run(self):
        self.get_logger().info('控制指南: w-前进 s-后退 a-左转 d-右转 q-停止')
        twist = Twist()
        
        while rclpy.ok():
            key = self.get_key()
            
            if key == 'w':
                twist.linear.x = self.speed
                twist.angular.z = 0.0
                self.get_logger().info('前进')
            elif key == 's':
                twist.linear.x = -self.speed
                twist.angular.z = 0.0
                self.get_logger().info('后退')
            elif key == 'a':
                twist.linear.x = 0.0
                twist.angular.z = self.turn
                self.get_logger().info('左转')
            elif key == 'd':
                twist.linear.x = 0.0
                twist.angular.z = -self.turn
                self.get_logger().info('右转')
            elif key == 'q':
                twist.linear.x = 0.0
                twist.angular.z = 0.0
                self.get_logger().info('停止')
            elif key == '\x03':
                break
            else:
                continue
                
            self.publisher.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleBotKeyboard()
    node.run()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
