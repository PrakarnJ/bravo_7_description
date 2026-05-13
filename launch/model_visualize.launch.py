# Copyright 2026 Prakarn Jaroonsorn <prakarn.jrs@gmail.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch.launch_description_sources import AnyLaunchDescriptionSource


def generate_launch_description():

    rviz_config_path = os.path.join(get_package_share_directory(
        'bravo_7_description'), 'rviz', 'model_visualize.rviz')
    
    use_sim_time = LaunchConfiguration('use_sim_time')
    model = LaunchConfiguration('model')

    declare_use_sim_time_cmd = DeclareLaunchArgument(
        'use_sim_time',
        default_value='false',
        description='Use simulation (Gazebo) clock if true')

    declare_model_cmd = DeclareLaunchArgument(
        'model',
        default_value='bravo_7_robot.xacro',
        description='Robot model .xacro')

    robot_description = IncludeLaunchDescription(AnyLaunchDescriptionSource(os.path.join(
        get_package_share_directory('bravo_7_description'), 'launch', 'robot_description.launch.py')),
        launch_arguments={'use_sim_time': use_sim_time, 'model': model}.items()
    )

    rviz2 = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2_model_visualize',
        output='screen',
        arguments=['-d', rviz_config_path]
    )

    joint_state_publisher = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher',
        output='screen'
    )

    ld = LaunchDescription()

    ld.add_action(declare_use_sim_time_cmd)
    ld.add_action(declare_model_cmd)
    ld.add_action(robot_description)
    ld.add_action(rviz2)
    ld.add_action(joint_state_publisher)

    return ld
