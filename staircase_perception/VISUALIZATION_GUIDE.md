# DLIO + Staircase Perception Visualization Guide

## Overview
This integration provides complete visualization of DLIO SLAM output alongside real-time staircase detection.

## Launch Options

### Option 1: Launch Everything Together (Recommended)
Launch DLIO, Staircase Perception, and RViz in one command:

```bash
ros2 launch staircase_perception dlio_staircase_full.launch.py
```

This will start:
- DLIO odometry and mapping nodes
- Staircase estimation and segmentation nodes
- Staircase marker visualization node
- RViz2 with combined visualization

### Option 2: Launch Separately

**Terminal 1 - DLIO:**
```bash
ros2 launch direct_lidar_inertial_odometry dlio.launch.py
```

**Terminal 2 - Staircase Perception:**
```bash
ros2 launch staircase_perception staircase_robot_nodes.launch.py launch_marker_publisher:=true
```

**Terminal 3 - RViz:**
```bash
rviz2 -d ~/ros2_ws/install/staircase_perception/share/staircase_perception/config/dlio_staircase.rviz
```

## What You'll See in RViz

### Frames Group
- **TF Tree**: Shows coordinate frame relationships
- **odom**: Odometry frame (larger axes)
- **base_link**: Robot base frame (smaller axes)

### DLIO Group
- **Deskewed Scan**: Current LiDAR scan (green points)
  - Motion-compensated point cloud
  - Updates in real-time
  - Size: 2 pixels per point

- **Dense Map**: Accumulated point cloud map (white, semi-transparent)
  - Shows the built-up environment map
  - Alpha: 0.3 for see-through effect
  - Updates as DLIO builds the map

- **DLIO Trajectory**: Robot path (yellow line)
  - Shows the complete trajectory
  - Line width: 0.15m
  - Updates continuously

- **Keyframes**: DLIO keyframe poses (orange arrows, disabled by default)
  - Can be enabled for debugging
  - Shows where DLIO stores map information

### Staircase Detection Group
- **Staircase Markers**: 3D visualization of detected stairs
  - Shows staircase geometry (steps, railings, etc.)
  - Different colors for different staircase parts
  - Published by staircase_marker_publisher node

- **Segmented Stairs**: Segmented stair point cloud (magenta, disabled by default)
  - Shows raw segmented points before processing
  - Can be enabled for debugging

## RViz Controls

### Camera Control
- **Orbit Mode** (default): Click and drag to rotate view
- **Move Camera**: Middle mouse button to pan
- **Zoom**: Scroll wheel

### Current View Settings
- **Target Frame**: base_link (follows robot)
- **Distance**: 15 meters
- **Pitch**: 0.5 (looking down at ~30°)
- **Yaw**: 3.14 (looking forward from behind robot)

### Tips
1. To follow the robot, keep "Target Frame" as "base_link"
2. To see the global map, change "Target Frame" to "odom"
3. Adjust "Distance" using scroll wheel for better view
4. Enable/disable displays by clicking checkboxes in left panel

## Topics Being Visualized

### DLIO Topics
- `/dlio/odom_node/pointcloud/deskewed` - Current scan
- `/dlio/map_node/map` - Dense map
- `/dlio/odom_node/path` - Trajectory
- `/dlio/odom_node/keyframes` - Keyframe poses

### Staircase Topics
- `/staircase_markers` - Staircase visualization markers
- `/simple_clutter_segmentation_node/segmented_stair_surface` - Segmented points

### Sensor Topics (inputs)
- `/livox/lidar` - LiDAR input
- `/livox/imu` - IMU input

## Troubleshooting

### No Point Cloud Visible
- Check if DLIO is running: `ros2 topic echo /dlio/odom_node/pointcloud/deskewed`
- Make sure Livox sensor is publishing data
- Check "Fixed Frame" is set to "odom" in RViz

### No Staircase Markers
- Ensure staircase_marker_publisher is launched
- Check if stairs are detected: `ros2 topic echo /staircase_estimation_robot_node/staircase_estimates`
- Markers only appear when stairs are detected

### RViz Performance Issues
- Reduce "Queue Size" for point clouds
- Increase "Decay Time" for Dense Map to 0 (don't accumulate)
- Disable unused displays

### TF Errors
- Verify DLIO is publishing transforms
- Check: `ros2 run tf2_ros tf2_echo odom base_link`

## Configuration Files

- **RViz Config**: `~/ros2_ws/src/staircase_autonomy/staircase_perception/config/dlio_staircase.rviz`
- **Launch File**: `~/ros2_ws/src/staircase_autonomy/staircase_perception/launch/dlio_staircase_full.launch.py`
- **Staircase Config**: `~/ros2_ws/src/staircase_autonomy/staircase_perception/config/unified_estimation_config.yaml`
- **DLIO Config**: `~/ros2_ws/src/direct_lidar_inertial_odometry/cfg/dlio.yaml`

## Advanced Usage

### Recording Data
```bash
ros2 bag record -a  # Record all topics
# or selective recording:
ros2 bag record /dlio/odom_node/pointcloud/deskewed /dlio/odom_node/odom /staircase_markers
```

### Playback with Visualization
```bash
ros2 bag play your_bag_file.db3 --clock
ros2 launch staircase_perception dlio_staircase_full.launch.py
```

### Save RViz Configuration
After adjusting views and displays:
1. File → Save Config As...
2. Save to your preferred location
3. Update launch file to use your config
