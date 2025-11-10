import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():

    # Obtener rutas
    pkg_name = 'my_arm_robot'
    world_path = os.path.join(get_package_share_directory(pkg_name), 'worlds', 'empty.world')
    urdf_path = os.path.join(get_package_share_directory(pkg_name), 'urdf', 'simple_arm_controllers.urdf')
    controllers_path = os.path.join(get_package_share_directory(pkg_name), 'config', 'arm_controllers.yaml')
    
    # Leer URDF
    with open(urdf_path, 'r') as file:
        robot_description = file.read()

    return LaunchDescription([
        # Lanzar Gazebo
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                os.path.join(get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')
            ]),
            launch_arguments={
                'world': world_path,
                'verbose': 'true'
            }.items()
        ),

        # Publicar el modelo del robot
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),

        # Spawnear el robot en Gazebo
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            output='screen',
            arguments=['-entity', 'simple_arm', '-topic', 'robot_description']
        ),

        # Cargar controladores
        Node(
            package="controller_manager",
            executable="spawner",
            arguments=["joint_trajectory_controller", "-c", "/controller_manager"],
        ),

        # Broadcaster de estados de articulaciones
        Node(
            package="controller_manager",
            executable="spawner",
            arguments=["joint_state_broadcaster", "-c", "/controller_manager"],
        ),
    ])
