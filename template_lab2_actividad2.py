import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MentorPiController(Node):
    def __init__(self):
        # se inicializa el nodo con el nombre que le queramos dar
        super().__init__("nombre?")
        # se crea el publicador de velocidades
        self.cmd_vel_publisher_ = self.create_publisher(Twist, "tópico?", 10)
        # se crea un timer para publicar la velocidad cada t segundos
        t = ...
        self.create_timer(t, self.publish_velocity)
        # se avisa que se inició el nodo
        self.get_logger().info("Nodo de comandos de velocidad iniciado.")
    
    def publish_velocity(self):
        msg = Twist()
        # ASEGURARSE DE LIMITAR LAS MAGNITUDES DE VELOCIDADES A 0.5
        msg.linear.x = ...
        msg.linear.y = ...
        msg.angular.z = ...
        self.cmd_vel_publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = MentorPiController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass