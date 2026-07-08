# ROS2-Academy-for-Beginners

![Gazebo截图](./robot_sim_demo.png)

## 1. ROS2 (Humble) 安装

基于 Ubuntu 22.04。

```bash
# 设置 UTF-8 locale
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# 添加 ROS2 源
sudo apt install software-properties-common
sudo add-apt-repository universe
sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# 安装 ROS2 Humble 桌面版
sudo apt update
sudo apt install ros-humble-desktop python3-rosdep git -y
```

没有科学上网工具的替代安装方法
```bash
wget http://fishros.com/install -O fishros && bash fishros
```
脚本运行后，会出现一个功能选择界面。输入数字 3，然后按回车，选择 [3]:一键安装:rosdepc

## 2. rosdep 初始化


```bash
# 需要科学上网
sudo rosdep init
rosdep update
```

如无科学上网工具

```bash
# 需要科学上网
sudo rosdepc init
rosdepc update
```
 
## 3. 课程代码编译

```bash
# 创建并进入工作空间
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src

git clone git@gitee.com:ros-institute/ros2-academy-for-beginners.git

# 安装依赖
rosdep install --from-paths src --ignore-src -r -y
或
rosdepc install --from-paths src --ignore-src -r -y

# 编译
source /opt/ros/humble/setup.bash
colcon build --symlink-install

# 每次新终端加载环境
source ~/ros2_ws/install/setup.bash
```

> 可在 `~/.bashrc` 末尾添加 `source ~/ros2_ws/install/setup.bash` 免去手动 source。

## 4. Gazebo 仿真启动

> 需要安装 Gazebo (Ignition Garden)：`sudo apt install ros-humble-ros-gz`

启动 Gazebo 博物馆仿真（所有参数内置，无需传参）：

```bash
ros2 launch robot_sim_demo_ros2 gazebo_sim.launch.py
```

如需自定义参数，可使用完整启动文件：

```bash
# Gazebo 完整模式（带 GUI）
ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_gazebo:=true gz_headless:=false

# Gazebo 无头模式
ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_gazebo:=true gz_headless:=true

# 关闭 RViz
ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py use_rviz:=false
```

## 5. ROS2 (Humble) 包

### robot_sim_demo_ros2
ROS2 版 Xbot-U Gazebo 仿真（Ignition/Garden），支持 ros2_control、twist_mux。
- `ros2 launch robot_sim_demo_ros2 sim_bringup.launch.py` — 默认（无 Gazebo）
- `ros2 launch robot_sim_demo_ros2 gazebo_sim.launch.py` — Gazebo 一键启动（参数内置）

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