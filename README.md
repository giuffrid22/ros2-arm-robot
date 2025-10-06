# Brazo Robótico en ROS2

Proyecto de desarrollo de un brazo robótico simulado en ROS2 Humble.

## 🎯 Objetivo
Crear un brazo robótico simulado con control básico en ROS2, desde cero hasta un sistema funcional.

## 📅 Timeline (5 semanas)
- **Semana 1**: Entorno de desarrollo listo ✅
- **Semana 2**: Modelo básico del brazo (URDF)
- **Semana 3**: Control en Python
- **Semana 4**: Mejoras y documentación
- **Semana 5**: Demo final y entrega

## 🚀 Estado Actual
- ✅ ROS2 Humble instalado
- ✅ Gazebo + ROS2 integrado
- ✅ Workspace configurado
- ✅ Nodo de prueba funcionando

## 📁 Estructura
ros2_arm_ws/
└── src/
    └── my_arm_robot/
        ├── package.xml
        ├── setup.py
        ├── setup.cfg
        ├── resource/
        └── my_arm_robot/
            ├── __init__.py
            └── test_node.py  ← ✅ FUNCIONANDO

## 🛠 Instalación
```bash
cd ~/ros2_arm_ws
colcon build --packages-select my_arm_robot
source install/setup.bash
ros2 run my_arm_robot test_node

## 📝 Licencia
MIT
