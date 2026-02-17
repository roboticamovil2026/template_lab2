import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class MentorPiSensor(Node):
    def __init__(self):
        # se inicializa el nodo con el nombre que le queramos dar
        super().__init__("nombre?")
        # se crea el subscriptor que recibirá la información de los sensores
        self.sensor_subscriber = self.create_subscription(LaserScan, "topico?", self.callback_sensor, 10)
        # se avisa que se inició el nodo
        self.get_logger().info("Nodo de captura de distancias iniciado.")

    def callback_sensor(self, msg):
        lecturas = msg.ranges
        # COMPLETAR PARA IMPRIMIR LA INFORMACION EN LA TERMINAL
        # ...

def main(args=None):
    rclpy.init(args=args)
    node = MentorPiSensor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass