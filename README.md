# ROS2-Academy-for-Beginners


## ROS2 (Humble) 包

以下包位于 `src/`，基于 ament_cmake / ament_python 构建。

```bash
sudo apt install python3-rosdep 
sudo rosdep init #需要科学上网
rosdep update #需要科学上网
mkdir 工作空间
cd 工作空间
#拷贝源码到src目录
rosdep install --from-paths src --ignore-src -r -y
colcon build
```

### robot_sim_demo_ros2
ROS2 版 Xbot-U Gazebo 仿真（Ignition/Garden），支持 ros2_control、twist_mux。
- `ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py` — 默认（无 Gazebo）
- `ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_gazebo:=true gz_headless:=false` — Gazebo 完整模式
- `ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_gazebo:=true gz_headless:=true` — Gazebo 无头模式
- `ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_rviz:=false` — 关闭 RViz
- Pixi 快捷命令：`pixi run robot-sim-demo` / `robot-sim-demo-headless` / `robot-sim-demo-gazebo` / `robot-sim-demo-gazebo-headless`

### topic_demo_interfaces
Topic 演示自定义接口包（消息、服务、动作定义）。
- 启动命令：无（接口定义包）

### topic_demo_cpp
C++ Topic（话题）通信示例。
- `ros2 run topic_demo_cpp talker` — C++ 发布者
- `ros2 run topic_demo_cpp listener` — C++ 订阅者
- Pixi 快捷命令：`pixi run topic-cpp-talker` / `topic-cpp-listener`

### topic_demo_py
Python Topic（话题）通信示例。
- `ros2 run topic_demo_py pytalker` — Python 发布者
- `ros2 run topic_demo_py pylistener` — Python 订阅者
- Pixi 快捷命令：`pixi run topic-py-talker` / `topic-py-listener`

### service_demo_interfaces
Service 演示自定义接口包。
- 启动命令：无（接口定义包）

### service_demo_cpp
C++ Service（服务）通信示例。
- `ros2 run service_demo_cpp server` — C++ 服务端
- `ros2 run service_demo_cpp client` — C++ 客户端
- Pixi 快捷命令：`pixi run service-cpp-server` / `service-cpp-client`

### service_demo_py
Python Service（服务）通信示例。
- `ros2 run service_demo_py server_demo` — Python 服务端
- `ros2 run service_demo_py client_demo` — Python 客户端
- Pixi 快捷命令：`pixi run service-py-server` / `service-py-client`

### action_demo_interfaces
Action 演示自定义接口包。
- 启动命令：无（接口定义包）

### action_demo_cpp
C++ Action（动作）通信示例。
- `ros2 run action_demo_cpp dishes_server` — C++ 服务端
- `ros2 run action_demo_cpp dishes_client` — C++ 客户端
- Pixi 快捷命令：`pixi run action-cpp-server` / `action-cpp-client`

### action_demo_py
Python Action（动作）通信示例。
- `ros2 run action_demo_py dishes_server` — Python 服务端
- `ros2 run action_demo_py dishes_client` — Python 客户端
- Pixi 快捷命令：`pixi run action-py-server` / `action-py-client`

### msgs_demo_interfaces
ROS2 接口定义包（消息、服务、动作），迁移自 `msgs_demo`。
- 启动命令：无（接口定义包）

### param_demo_cpp
C++ 参数服务器示例。
- `ros2 run param_demo_cpp param_demo_cpp_node`
- Pixi 快捷命令：`pixi run param-cpp`

### param_demo_py
Python 参数服务器示例。
- `ros2 run param_demo_py param_demo`
- Pixi 快捷命令：`pixi run param-py`

### name_demo_cpp
ROS2 命名空间与参数示例，在 `academy` 命名空间下设置全局/局部参数。
- `ros2 launch name_demo_cpp demo.launch.py`
- Pixi 快捷命令：`pixi run name-demo`

### tf_demo_cpp
C++ TF2 示例：欧拉角/四元数、坐标变换、TF 广播/监听。
- `ros2 run tf_demo_cpp euler_to_quaternion`
- `ros2 run tf_demo_cpp quaternion_to_euler`
- `ros2 run tf_demo_cpp coordinate_transformation`
- `ros2 run tf_demo_cpp tf_broadcaster`
- `ros2 run tf_demo_cpp tf_listener`
- Pixi 快捷命令：`pixi run tf-cpp-euler-to-quaternion` / `tf-cpp-quaternion-to-euler` / `tf-cpp-coordinate` / `tf-cpp-broadcaster` / `tf-cpp-listener`

### tf_demo_py
Python TF2 示例：坐标变换、TF 广播/监听。
- `ros2 run tf_demo_py coordinate_transformation`
- `ros2 run tf_demo_py py_tf_broadcaster`
- `ros2 run tf_demo_py py_tf_listener`
- Pixi 快捷命令：`pixi run tf-py-coordinate` / `tf-py-broadcaster` / `tf-py-listener`

### tf_follower_ros2
ROS2 TF 跟随示例：跟踪目标帧并发布速度指令，包含圆形运动伪目标用于无 Gazebo 测试。
- `ros2 run tf_follower_ros2 tf_follower`
- `ros2 launch tf_follower_ros2 tf_follower_demo.launch.py` — 完整演示
- Pixi 快捷命令：`pixi run tf-follower` / `tf-follower-demo`

### urdf_demo_ros2
ROS2 URDF/xacro 机器人建模可视化，显示各种模型于 RViz2。
- `ros2 launch urdf_demo_ros2 display_urdf_link_joint.launch.py`
- `ros2 launch urdf_demo_ros2 display_urdf_link_position.launch.py`
- `ros2 launch urdf_demo_ros2 display_urdf_color_geometry.launch.py`
- `ros2 launch urdf_demo_ros2 display_xacro.launch.py`
- Pixi 快捷命令：`pixi run urdf-link-joint` / `urdf-link-position` / `urdf-color-geometry` / `urdf-xacro`

### navigation_sim_demo_ros2
ROS2 Nav2 导航栈：map_server、AMCL、控制器（DWB）、规划器（NavFn）、行为树导航。
- `ros2 launch navigation_sim_demo_ros2 nav2_demo.launch.py` — 默认
- `ros2 launch navigation_sim_demo_ros2 nav2_demo.launch.py use_gazebo:=true gz_headless:=false use_sim_time:=true` — Gazebo 完整模式
- `ros2 launch navigation_sim_demo_ros2 nav2_demo.launch.py use_gazebo:=true gz_headless:=true use_sim_time:=true` — Gazebo 无头模式
- `ros2 run navigation_sim_demo_ros2 nav_goal_runner` — 发送导航目标
- Pixi 快捷命令：`pixi run nav2-demo` / `nav2-demo-gazebo` / `nav2-demo-gazebo-headless`

### slam_sim_demo_ros2
ROS2 SLAM 示例：slam_toolbox（激光雷达和深度相机两种模式）。
- `ros2 launch slam_sim_demo_ros2 slam_demo.launch.py` — 激光 SLAM
- `ros2 launch slam_sim_demo_ros2 slam_demo.launch.py use_gazebo:=true gz_headless:=false use_sim_time:=true` — Gazebo 激光 SLAM
- `ros2 launch slam_sim_demo_ros2 slam_depth_demo.launch.py use_gazebo:=true gz_headless:=false use_sim_time:=true` — Gazebo 深度相机 SLAM
- `ros2 run slam_sim_demo_ros2 slam_map_runner` — SLAM 建图检测
- Pixi 快捷命令：`pixi run slam-demo` / `slam-demo-gazebo` / `slam-depth-demo-gazebo`

### xarm_moveit2_demo
XBot-Arm MoveIt2 运动规划示例：正逆运动学、直线/弧线运动、障碍物规划、物体抓取。
- `ros2 run xarm_moveit2_demo fk_demo`
- `ros2 run xarm_moveit2_demo ik_demo`
- `ros2 run xarm_moveit2_demo beeline_demo`
- `ros2 run xarm_moveit2_demo arcline_demo`
- `ros2 run xarm_moveit2_demo obstacles_demo`
- `ros2 run xarm_moveit2_demo attach_demo`
- `ros2 run xarm_moveit2_demo test_fk_ik`
- `ros2 run xarm_moveit2_demo test_rectangle`
- `ros2 run xarm_moveit2_demo test_scene`
- `ros2 run xarm_moveit2_demo test_pick_place`

### xarm_vision_ros2
XBot-Arm 视觉引导抓取：AR 标签位姿检测、颜色检测、循环拾取。
- `ros2 run xarm_vision_ros2 ar_tags_pose`
- `ros2 run xarm_vision_ros2 cv_bridge_demo`
- `ros2 run xarm_vision_ros2 color_detection`
- `ros2 run xarm_vision_ros2 pub_camera_tf`
- `ros2 run xarm_vision_ros2 cycle_pickup`

---