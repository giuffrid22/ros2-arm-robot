# launch/display_arm.launch.py

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

def generate_launch_description():

    # --- CORRECCIÓN 1: Encontrar el archivo URDF dinámicamente ---
    # Nombre del paquete y del archivo URDF
    pkg_name = 'my_arm_robot'
    urdf_file_name = 'simple_arm.urdf'

    # Obtener la ruta completa al archivo URDF
    urdf_path = os.path.join(
        get_package_share_directory(pkg_name),
        'urdf',
        urdf_file_name
    )

    # Abrir y leer el archivo URDF para pasarlo como parámetro
    with open(urdf_path, 'r') as file:
        robot_description = file.read()
    # --- FIN DE LA CORRECCIÓN 1 ---

    return LaunchDescription([
        # Nodo que publica el estado del robot a partir del URDF
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}] # Usamos la variable con el contenido del URDF
        ),

        # Nodo que proporciona una GUI para mover las articulaciones
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),

        # Nodo que lanza RViz2
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            # --- CORRECCIÓN 2: Eliminamos la configuración por ahora ---
            # Dejaremos que RViz se abra con su configuración por defecto.
            # Más adelante crearemos y guardaremos nuestro propio archivo de configuración.
            # arguments=['-d', os.path.join(get_package_share_directory(pkg_name), 'config', 'arm_config.rviz')]
        ),
    ])
