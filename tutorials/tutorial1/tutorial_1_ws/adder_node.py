import rclpy
from rclpy.node import Node

from std_msgs.msg import Int16


class AdderNode(Node):
    def __init__(self):
        super().__init__("listener_node")
        self.operand_1: int | None = None
        self.operand_2: int | None = None

        self.subscriber = self.create_subscription(Int16, "operands", self.recv_operand, 10)
        self.sum_publisher = self.create_publisher(msg_type=Int16, topic="sum", qos_profile=10)

    def recv_operand(self, msg: Int16):
        if self.operand_1 is None:
            self.operand_1 = int(msg.data)
            self.get_logger().info('Got operand_1: "%d"' % msg.data)
            return
        elif self.operand_2 is None:
            self.operand_2 = int(msg.data)
            self.get_logger().info('Got operand_2: "%d"' % msg.data)
            self.do_add()
            return
        else:
            self.get_logger().info("Uh oh! Waiting on math.")

    def do_add(self):
        if self.operand_1 is None or self.operand_2 is None:
            self.get_logger().error("Cannot add until both operands are set.")
            return
        sum = self.operand_1 + self.operand_2

        msg = Int16()
        msg.data = sum
        self.sum_publisher.publish(msg)
        self.get_logger().info(f"Publishing sum: {sum}")
        self.operand_1 = None
        self.operand_2 = None


def main(args=None):
    rclpy.init(args=args)

    n = AdderNode()

    rclpy.spin(n)

    rclpy.shutdown()


if __name__ == "__main__":
    main()
