#!/usr/bin/env python3
"""
Monitor and print staircase detections with detailed information
"""

import rclpy
from rclpy.node import Node
from staircase_msgs.msg import StaircaseMsg
from colorama import Fore, Back, Style, init

# Initialize colorama
init(autoreset=True)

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
        self.last_staircase_id = None
        
        self.get_logger().info(
            f"\n{Fore.CYAN}{Style.BRIGHT}{'='*80}\n"
            f"    STAIRCASE DETECTION MONITOR STARTED\n"
            f"    Listening to: /staircase_estimation_robot_node/staircase_estimates\n"
            f"{'='*80}{Style.RESET_ALL}\n"
        )
    
    def staircase_callback(self, msg):
        self.detection_count += 1
        
        # Determine direction
        if msg.is_up:
            direction = f"{Fore.GREEN}{Style.BRIGHT}ASCENDING (UP){Style.RESET_ALL}"
            icon = "⬆️"
        else:
            direction = f"{Fore.YELLOW}{Style.BRIGHT}DESCENDING (DOWN){Style.RESET_ALL}"
            icon = "⬇️"
        
        # Print detection header
        print(f"\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT} {icon} STAIRCASE DETECTED #{self.detection_count} {Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'─'*80}{Style.RESET_ALL}")
        
        # Basic information
        print(f"{Fore.WHITE}{Style.BRIGHT}Direction:{Style.RESET_ALL}     {direction}")
        print(f"{Fore.WHITE}{Style.BRIGHT}Staircase ID:{Style.RESET_ALL}  {Fore.MAGENTA}{msg.id}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{Style.BRIGHT}Robot Name:{Style.RESET_ALL}    {Fore.CYAN}{msg.robot_name}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{Style.BRIGHT}Frame ID:{Style.RESET_ALL}      {msg.header.frame_id}")
        
        # Staircase geometry
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}Staircase Geometry:{Style.RESET_ALL}")
        print(f"  • Number of Steps:  {Fore.GREEN}{msg.num_steps}{Style.RESET_ALL}")
        print(f"  • Step Height:      {Fore.GREEN}{msg.step_height:.3f} m{Style.RESET_ALL}")
        print(f"  • Step Width:       {Fore.GREEN}{msg.step_width:.3f} m{Style.RESET_ALL}")
        print(f"  • Step Depth:       {Fore.GREEN}{msg.step_depth:.3f} m{Style.RESET_ALL}")
        print(f"  • Total Height:     {Fore.GREEN}{msg.num_steps * msg.step_height:.3f} m{Style.RESET_ALL}")
        print(f"  • Total Length:     {Fore.GREEN}{msg.num_steps * msg.step_depth:.3f} m{Style.RESET_ALL}")
        
        # Position information
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}Staircase Position:{Style.RESET_ALL}")
        print(f"  • X: {Fore.CYAN}{msg.pose.position.x:7.3f} m{Style.RESET_ALL}")
        print(f"  • Y: {Fore.CYAN}{msg.pose.position.y:7.3f} m{Style.RESET_ALL}")
        print(f"  • Z: {Fore.CYAN}{msg.pose.position.z:7.3f} m{Style.RESET_ALL}")
        
        # Orientation
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}Orientation (Quaternion):{Style.RESET_ALL}")
        print(f"  • w: {msg.pose.orientation.w:6.3f}")
        print(f"  • x: {msg.pose.orientation.x:6.3f}")
        print(f"  • y: {msg.pose.orientation.y:6.3f}")
        print(f"  • z: {msg.pose.orientation.z:6.3f}")
        
        # Distance from robot
        robot_x = msg.robot_transform.translation.x
        robot_y = msg.robot_transform.translation.y
        robot_z = msg.robot_transform.translation.z
        
        stair_x = msg.pose.position.x
        stair_y = msg.pose.position.y
        stair_z = msg.pose.position.z
        
        distance_2d = ((stair_x - robot_x)**2 + (stair_y - robot_y)**2)**0.5
        distance_3d = ((stair_x - robot_x)**2 + (stair_y - robot_y)**2 + (stair_z - robot_z)**2)**0.5
        
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}Distance from Robot:{Style.RESET_ALL}")
        print(f"  • Horizontal: {Fore.MAGENTA}{distance_2d:.3f} m{Style.RESET_ALL}")
        print(f"  • 3D:         {Fore.MAGENTA}{distance_3d:.3f} m{Style.RESET_ALL}")
        
        # Confidence/Quality metrics if available
        if hasattr(msg, 'confidence'):
            print(f"\n{Fore.YELLOW}{Style.BRIGHT}Quality:{Style.RESET_ALL}")
            print(f"  • Confidence: {msg.confidence:.2%}")
        
        print(f"{Fore.CYAN}{'─'*80}{Style.RESET_ALL}\n")
        
        # Update last ID
        self.last_staircase_id = msg.id

def main(args=None):
    rclpy.init(args=args)
    
    monitor = StaircaseMonitor()
    
    try:
        rclpy.spin(monitor)
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}{Style.BRIGHT}Monitor stopped by user{Style.RESET_ALL}")
    finally:
        monitor.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
