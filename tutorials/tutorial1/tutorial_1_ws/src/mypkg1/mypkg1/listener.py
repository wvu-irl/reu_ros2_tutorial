import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class MinimalListener(Node):
    def __init__(self):
        super().__init__("listener_node")
        self.publisher_ = self.create_subscription(String, "chatter", self.subscriber_cb, 10)

    def subscriber_cb(self, msg: String):
        self.get_logger().info('I heard: "%s"' % msg.data)


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalListener()

    rclpy.spin(minimal_publisher)

    rclpy.shutdown()


if __name__ == "__main__":
    main()
