#!/usr/bin/env python3
"""
Simple staircase detection monitor - prints to terminal when stairs are detected
"""

import rclpy
from rclpy.node import Node
from staircase_msgs.msg import StaircaseMsg

class StaircaseMonitor(Node):
    def __init__(self):
        super().__init__('staircase_monitor')
        
        self.subscription = self.create_subscription(
            StaircaseMsg,
            '/staircase_estimation_robot_node/staircase_estimates',
            self.staircase_callback,
            10
        )
        
        self.detection_count = 0
        
        print("\n" + "="*80)
        print("    STAIRCASE DETECTION MONITOR STARTED")
        print("    Listening to: /staircase_estimation_robot_node/staircase_estimates")
        print("="*80 + "\n")
    
    def staircase_callback(self, msg):
        self.detection_count += 1
        
        # Determine direction based on step geometry
        # If steps go up in Z, it's ascending stairs
        if len(msg.steps_start_p) > 1:
            avg_z_start = sum(p.z for p in msg.steps_start_p) / len(msg.steps_start_p)
            avg_z_end = sum(p.z for p in msg.steps_end_p) / len(msg.steps_end_p)
            if avg_z_end > avg_z_start:
                direction = "ASCENDING (UP) ⬆"
            elif avg_z_end < avg_z_start:
                direction = "DESCENDING (DOWN) ⬇"
            else:
                direction = "LEVEL (PLATFORM)"
        else:
            direction = "UNKNOWN"
        
        # Print detection header
        print("\n" + "="*80)
        print(f">>> STAIRCASE DETECTED #{self.detection_count} <<<")
        print("="*80)
        
        # Basic information
        print(f"\nDirection:      {direction}")
        print(f"Staircase ID:   {msg.stair_id}")
        print(f"Step Count:     {msg.stair_count}")
        print(f"Robot ID:       {msg.robot_id}")
        print(f"Frame ID:       {msg.frame_id}")
        
        # Staircase geometry
        print(f"\n--- Staircase Geometry ---")
        print(f"  Number of Steps:  {msg.stair_count}")
        print(f"  Step Height:      {msg.stair_height:.3f} m")
        print(f"  Step Width:       {msg.stair_width:.3f} m")
        print(f"  Step Depth:       {msg.stair_depth:.3f} m")
        print(f"  Curvature:        {msg.stair_curvature:.3f}")
        print(f"  Total Height:     {msg.stair_count * msg.stair_height:.3f} m")
        print(f"  Total Length:     {msg.stair_count * msg.stair_depth:.3f} m")
        
        # Position information (first step)
        if len(msg.steps_start_p) > 0:
            print(f"\n--- First Step Position ---")
            print(f"  Start X: {msg.steps_start_p[0].x:7.3f} m")
            print(f"  Start Y: {msg.steps_start_p[0].y:7.3f} m")
            print(f"  Start Z: {msg.steps_start_p[0].z:7.3f} m")
            
            # Calculate distance to first step
            distance_2d = (msg.steps_start_p[0].x**2 + msg.steps_start_p[0].y**2)**0.5
            distance_3d = (msg.steps_start_p[0].x**2 + msg.steps_start_p[0].y**2 + msg.steps_start_p[0].z**2)**0.5
            
            print(f"\n--- Distance to First Step ---")
            print(f"  Horizontal: {distance_2d:.3f} m")
            print(f"  3D:         {distance_3d:.3f} m")
        
        print("\n" + "="*80 + "\n")

def main(args=None):
    rclpy.init(args=args)
    
    monitor = StaircaseMonitor()
    
    try:
        rclpy.spin(monitor)
    except KeyboardInterrupt:
        print("\n>>> Monitor stopped by user <<<\n")
    finally:
        monitor.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
