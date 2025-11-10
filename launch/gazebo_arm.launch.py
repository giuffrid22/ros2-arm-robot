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
    urdf_path = os.path.join(get_package_share_directory(pkg_name), 'urdf', 'simple_arm_gazebo.urdf')
    
    # Leer URDF
    with open(urdf_path, 'r') as file:
        robot_description = file.read()

    return LaunchDescription([
        # Lanzar Gazebo con mundo vacío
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

        # Publicador de estados de articulaciones
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            output='screen',
            parameters=[{'source_list': ['joint_states']}]
        ),
    ])

