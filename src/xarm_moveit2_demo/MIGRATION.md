# xmarm-code ROS 1 (Kinetic) → ROS 2 (MoveIt2) 迁移报告

> **源目录**：`xmarm-code/`（中科院软件所 XBot-Arm 机械臂课程代码）  
> **目标目录**：`ros2_ws/src/xarm_moveit2_demo/` + `xarm_vision_ros2/`  
> **迁移日期**：2026-07-08  

---

## 1. 源项目概览

| 项目 | 详情 |
|------|------|
| **路径** | `C:\Users\tiger\Desktop\新建文件夹\xmarm-code` |
| **平台** | XBot-Arm / xarm — 6-DOF 机械臂 + 2指夹爪 |
| **ROS 版本** | ROS Kinetic/Melodic (Python 2) + Noetic (Python 3) |
| **构建系统** | Catkin (`catkin_make`) |
| **作者** | 王晓云 / 刘晨，中科院软件所 (ISCAS) |
| **用途** | 机械臂课程代码、实验代码和课后题代码 |

### 源包结构（5 个包，93 个文件）

| 包名 | 类型 | 功能 |
|------|------|------|
| **`xarm_code`** | 元包 | 汇总依赖所有子包 |
| **`urdf_demo`** | 演示 | 关节状态发布 + RViz 可视化 |
| **`myarm_description`** | 模型 | URDF/XACRO 机械臂描述文件 |
| **`xarm_moveit_demo`** | 核心 | MoveIt 运动规划全套演示（14个脚本） |
| **`xarm_vision`** | 高级 | 视觉引导抓取（AR标签+YOLO+手眼标定，10个脚本） |

---

## 2. 机械臂运动学结构

```
base_link
  → joint1 (revolute, Z轴, ±2.96 rad) → arm_link1
    → joint2 (revolute, Y轴, ±2.09 rad) → arm_link2
      → joint3 (revolute, Y轴, ±2.09 rad) → arm_link3
        → gripper_base (fixed)
          → finger1_joint (prismatic) → finger1_link
          → finger2_joint (prismatic) → finger2_link
          → gripper_centor_link (末端执行器坐标系，用于 IK)
```

另有 `marm.xacro` 定义了完整 6-DOF 关节臂 + prismatic 夹爪。

---

## 3. 迁移范围

| 源包 (ROS 1) | 目标包 (ROS 2) | 文件数 | 迁移内容 |
|------|------|:--:|------|
| `xarm_moveit_demo/` | `xarm_moveit2_demo/` | 13 `.py` | MoveIt Commander → moveit_py |
| `xarm_vision/` | `xarm_vision_ros2/` | 5 `.py` | 话题/服务/AR → rclpy |
| `xarm_code/` (元包) | 废弃 | — | ROS 2 不需要元包 |
| `myarm_description/` | 保持不变 | — | URDF/XACRO 文件无需修改 |
| `urdf_demo/` | 保持不变 | — | 与现有 ros2_ws 中 urdf_demo_ros2 重复 |

---

## 4. API 迁移对照表

### 4.1 通用 ROS API

| ROS 1 (rospy) | ROS 2 (rclpy) |
|---|---|
| `rospy.init_node(name)` | `class Node: super().__init__(name)` |
| `rospy.spin()` | `rclpy.spin(node)` |
| `rospy.sleep(n)` | `time.sleep(n)` |
| `rospy.loginfo(msg)` | `self.get_logger().info(msg)` |
| `rospy.logwarn(msg)` | `self.get_logger().warn(msg)` |
| `rospy.logerr(msg)` | `self.get_logger().error(msg)` |
| `rospy.get_param('key', default)` | `self.declare_parameter('key', default)` + `self.get_parameter('key').value` |
| `rospy.Publisher(topic, type, qs)` | `self.create_publisher(type, topic, qos)` |
| `rospy.Subscriber(topic, type, cb)` | `self.create_subscription(type, topic, cb, qos)` |
| `rospy.Service(name, type, cb)` | `self.create_service(type, name, cb)` |
| `rospy.Time.now()` | `self.get_clock().now()` |
| `rospy.ROSInterruptException` | `KeyboardInterrupt` |

### 4.2 MoveIt API

| ROS 1 (moveit_commander) | ROS 2 (moveit_py) |
|---|---|
| `moveit_commander.roscpp_initialize(sys.argv)` | `MoveItPy(node=self)` |
| `MoveGroupCommander('xarm')` | `self.moveit.get_planning_component('xarm')` |
| `arm.go()` | `component.plan()` + `component.execute(traj)` |
| `arm.plan()` → 返回 `traj` | `component.plan()` → 返回 `PlanningResult` |
| `arm.execute(traj)` | `component.execute(plan_result.trajectory)` |
| `arm.set_joint_value_target(pos)` | `component.set_joint_value_target(pos)` |
| `arm.set_pose_target(pose, link)` | `component.set_pose_target(pose, link)` |
| `arm.set_named_target('Home')` | `component.set_named_target('Home')` |
| `arm.set_start_state_to_current_state()` | 同 API |
| `arm.compute_cartesian_path(wps, step, jump, avoid)` | `component.plan_cartesian_path(wps, step, jump, avoid)` |
| `arm.pick(target, grasps)` | `component.pick(target, grasp_poses)` (API 有差异) |
| `arm.place(target, places)` | `component.place(target, place_poses)` (API 有差异) |
| `arm.get_current_pose(link)` → `PoseStamped` | 同 API |
| `arm.get_current_joint_values()` → `list` | 同 API |
| `arm.get_end_effector_link()` | `arm.get_end_effector_link()` (或手动指定) |
| `arm.set_pose_reference_frame(frame)` | 同 API |
| `arm.set_goal_position_tolerance(tol)` | 同 API |
| `arm.set_goal_orientation_tolerance(tol)` | 同 API |
| `arm.set_max_velocity_scaling_factor(f)` | 同 API |
| `arm.set_max_acceleration_scaling_factor(f)` | 同 API |
| `arm.set_planning_time(sec)` | 同 API |
| `arm.set_support_surface_name(name)` | 同 API |
| `PlanningSceneInterface()` | `self.moveit.get_planning_scene_monitor()` |
| `scene.add_box(id, pose, size)` | `CollisionObject` + `process_collision_object(obj)` |
| `scene.remove_world_object(id)` | `CollisionObject(operation=REMOVE)` + `process_collision_object()` |
| `scene.attach_object(link, name)` | `AttachedCollisionObject` + `process_attached_collision_object()` |
| `moveit_commander.roscpp_shutdown()` | `rclpy.shutdown()` |

### 4.3 TF2 / 几何 API

| ROS 1 | ROS 2 |
|---|---|
| `import tf` | `from tf2_ros import Buffer, TransformListener` |
| `tf.TransformListener()` | `Buffer()` + `TransformListener(buffer, node)` |
| `listener.lookupTransform()` | `buffer.lookup_transform()` (需 `rclpy.time.Time()`) |
| `tf.transformations.quaternion_from_euler(r,p,y)` | `from tf_transformations import quaternion_from_euler` |
| `geometry_msgs/PoseStamped` | `from geometry_msgs.msg import PoseStamped` (同类型) |
| `trajectory_msgs/JointTrajectory` | `from trajectory_msgs.msg import JointTrajectory` (同类型) |

### 4.4 构建系统 API

| ROS 1 | ROS 2 |
|---|---|
| `catkin_make` | `colcon build --symlink-install` |
| `package.xml` format 2 | `package.xml` format 3 |
| 无 `setup.py` (Python 包用 `CMakeLists.txt`) | 必须 `setup.py` + `setup.cfg` (ament_python) |
| XML Launch 文件 (`.launch`) | Python LaunchDescription (`.launch.py`) |
| `rospkg` | `ament_index_python` |
| `find_package(catkin REQUIRED)` | `find_package(ament_cmake REQUIRED)` |

---

## 5. 迁移输出清单

### 5.1 xarm_moveit2_demo（13 个脚本）

| 脚本 | 功能 | 对应 ROS 1 文件 |
|------|------|------|
| `moveit_fk_demo.py` | 正运动学：设置关节角 → 规划执行 | `moveit_fk_demo.py` |
| `moveit_ik_demo.py` | 逆运动学：目标位姿 → IK → 执行 + X轴偏移 | `moveit_ik_demo.py` |
| `moveit_beeline_demo.py` | 笛卡尔/非笛卡尔三角形路径 | `moveit_beeline_demo.py` |
| `moveit_arcline_demo.py` | Y-Z平面圆弧笛卡尔路径 | `moveit_arcline_demo.py` |
| `moveit_obstacles_demo.py` | 规划场景：桌/球/盒障碍 + 颜色可视化 | `moveit_obstacles_demo.py` |
| `moveit_attach_object_demo.py` | 末端工具附着/分离 | `moveit_attach_object_demo.py` |
| `pub_3d_target.py` | 发布正弦运动 3D 目标位姿 + Marker | `pub_3d_target.py` |
| `xarm_tracker.py` | 实时跟踪 /target_pose 运动目标 | `xarm_tracker.py` |
| `test_01_fk_ik.py` | **学生练习**：FK/IK 填空（6个TODO） | `test_01_fk_ik.py` |
| `test_02_rectangle.py` | **学生练习**：矩形笛卡尔路径填空 | `test_02_rectangle.py` |
| `test_03_planningscene.py` | **学生练习**：规划场景碰撞检测填空 | `test_03_planningscene.py` |
| `test_04_pick_place.py` | **学生练习**：Pick & Place 完整填空 | `test_04_pick_place.py` |
| `__init__.py` | 包初始化文件 | 新增 |

### 5.2 xarm_vision_ros2（5 个脚本）

| 脚本 | 功能 | 对应 ROS 1 文件 |
|------|------|------|
| `ar_tags_pose.py` | AR标签检测 → `/get_tag_pose` 服务 | `ar_tags_pose.py` |
| `cv_bridge_demo.py` | ROS ↔ OpenCV 图像转换 + 矩形绘制 | `cv_bridge_demo.py` |
| `color_detection_demo.py` | HSV颜色检测 + 轮廓显示 | `color_detection_demo.py` |
| `pub_camera_TF.py` | 手眼标定 TF 发布（YAML加载） | `pub_camera_TF.py` |
| `cycle_vision_pickup.py` | AR标签循环捡取 → 随机放置 | `cycle_vision_pickup.py` |

### 5.3 包结构文件（6 个）

| 文件 | 包 |
|------|-----|
| `package.xml` (format 3) | `xarm_moveit2_demo` |
| `setup.py` (12 entry_points) | `xarm_moveit2_demo` |
| `setup.cfg` | `xarm_moveit2_demo` |
| `package.xml` (format 3) | `xarm_vision_ros2` |
| `setup.py` (5 entry_points) | `xarm_vision_ros2` |
| `setup.cfg` | `xarm_vision_ros2` |

---

## 6. 已知限制

| 限制 | 说明 | 影响 |
|------|------|------|
| **pick/place API** | ROS 2 moveit_py 的 `pick()` / `place()` 方法与 ROS 1 有差异，需要实际 MoveIt2 配置运行验证 | test_04 和 moveit_pick_place_demo 需实际调测 |
| **AR 标签检测** | `ar_track_alvar` 在 ROS 2 中 topic/message 可能有变化 | xarm_vision 视觉脚本需安装对应 ROS 2 包 |
| **手眼标定** | `easy_handeye` 在 ROS 2 中无直接对应，改用 YAML 加载 | pub_camera_TF.py 已适配 |
| **动态参数 (dynamic_reconfigure)** | ROS 2 中改用 `declare_parameter` + `add_on_set_parameters_callback` | color_detection、pub_camera_TF 已完成适配 |
| **MoveIt2 启动配置** | 需要对应 `xarm_moveit_config` ROS 2 包 + SRDF + controller 配置 | 需单独安装 XBot-Arm 的 MoveIt2 配置包 |

---

## 7. 编译与使用

```bash
# 1. 将迁移包放入 ROS 2 工作空间
cp -r xarm_moveit2_demo xarm_vision_ros2 ~/ros2_ws/src/

# 2. 安装依赖
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y

# 3. 编译
colcon build --packages-select xarm_moveit2_demo xarm_vision_ros2 --symlink-install

# 4. 加载环境
source install/setup.bash

# 5. 运行演示
ros2 run xarm_moveit2_demo fk_demo    # 正运动学
ros2 run xarm_moveit2_demo ik_demo    # 逆运动学
ros2 run xarm_moveit2_demo beeline_demo --ros-args -p cartesian:=true
ros2 run xarm_moveit2_demo test_fk_ik  # 学生练习1
```
