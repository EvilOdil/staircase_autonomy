# Staircase Detection Monitoring Guide

## Problem
When running `dlio_staircase_full.launch.py`, DLIO outputs a lot of terminal messages that hide staircase detection notifications.

## Solution
Use a dedicated monitoring script in a separate terminal to clearly see when staircases are detected.

## Usage

### Option 1: Run the monitoring script in a separate terminal

**Terminal 1 - Launch the full system:**
```bash
ros2 launch staircase_perception dlio_staircase_full.launch.py
```

**Terminal 2 - Run the staircase monitor:**
```bash
# Simple version (clean output)
ros2 run staircase_perception monitor_staircase_simple.py

# OR with colors (requires colorama: pip install colorama)
ros2 run staircase_perception monitor_staircase_detections.py
```

### Option 2: Launch components separately for cleaner output

**Terminal 1 - DLIO (in background or separate terminal):**
```bash
ros2 launch direct_lidar_inertial_odometry dlio.launch.py
```

**Terminal 2 - Staircase Perception:**
```bash
ros2 launch staircase_perception staircase_robot_nodes.launch.py launch_marker_publisher:=true
```

**Terminal 3 - Monitor detections:**
```bash
ros2 run staircase_perception monitor_staircase_simple.py
```

**Terminal 4 - RViz (optional):**
```bash
rviz2 -d ~/ros2_ws/install/staircase_perception/share/staircase_perception/config/dlio_staircase.rviz
```

## What the Monitor Shows

When a staircase is detected, you'll see:

```
================================================================================
>>> STAIRCASE DETECTED #1 <<<
================================================================================

Direction:      ASCENDING (UP) ⬆
Staircase ID:   12345
Robot Name:     robot
Frame ID:       odom

--- Staircase Geometry ---
  Number of Steps:  10
  Step Height:      0.180 m
  Step Width:       1.200 m
  Step Depth:       0.280 m
  Total Height:     1.800 m
  Total Length:     2.800 m

--- Staircase Position ---
  X:   5.234 m
  Y:  -2.156 m
  Z:   0.000 m

--- Distance from Robot ---
  Horizontal: 5.672 m
  3D:         5.672 m

================================================================================
```

## Alternative: Use ROS 2 Topic Echo

For quick checks without the monitor script:

```bash
# See raw messages
ros2 topic echo /staircase_estimation_robot_node/staircase_estimates

# See only when messages arrive
ros2 topic hz /staircase_estimation_robot_node/staircase_estimates
```

## Tips

1. **Keep monitor terminal visible**: Position the monitor terminal where you can easily see it
2. **Filter DLIO output**: You can redirect DLIO's output to a log file:
   ```bash
   ros2 launch direct_lidar_inertial_odometry dlio.launch.py 2>&1 | tee dlio.log
   ```
3. **Watch for patterns**: The monitor shows detection count, so you can see if the same staircase is being detected repeatedly
4. **Use RViz**: Visual confirmation in RViz is also very helpful

## Troubleshooting

### No detections showing up
- Check if staircase perception is running: `ros2 node list | grep staircase`
- Verify topic is publishing: `ros2 topic hz /staircase_estimation_robot_node/staircase_estimates`
- Check if detection is enabled (should be by default)

### Monitor script not found
- Rebuild the package: `colcon build --packages-select staircase_perception --symlink-install`
- Source the workspace: `source ~/ros2_ws/install/setup.bash`

### Script permission denied
- Make scripts executable:
  ```bash
  chmod +x ~/ros2_ws/src/staircase_autonomy/staircase_perception/scripts/*.py
  ```
