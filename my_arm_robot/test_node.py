#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class TestNode(Node):
    def __init__(self):
        super().__init__('test_node')
        
        # Crear un timer que se ejecute cada 2 segundos
        self.timer = self.create_timer(2.0, self.timer_callback)
        self.counter = 0
        
        self.get_logger().info('🚀 Nodo de prueba iniciado!')
        
    def timer_callback(self):
        self.counter += 1
        self.get_logger().info(f'✅ Mensaje #{self.counter} - ROS2 funcionando correctamente')
        
def main():
    rclpy.init()
    node = TestNode()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("\n🛑 Deteniendo nodo...")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
