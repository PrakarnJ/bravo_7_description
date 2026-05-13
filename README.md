# bravo_7_description

1. Robot visualization
    ```
    ros2 launch bravo_7_description model_visualize.launch.py model:=YOUR_ROBOT
    ```
    **Model real robot**

    bravo_7 arm: bravo_7_robot.xacro

    **Model sim robot**

    bravo_7 arm: bravo_7_robot.gazebo.xacro

2. Joint state publisher
    ```
    ros2 run joint_state_publisher_gui joint_state_publisher_gui
    ```
