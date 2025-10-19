#!/usr/bin/env python3
import rospy 
from geometry_msgs.msg import Twist 
from turtlesim.msg import Pose 
import sys # Added for robustness, although not strictly needed for basic function

# Global variable to store the turtle's pose data
current_pose = Pose()

def pose_callback(pose): 
    """
    Callback function executed every time a new Pose message is received.
    Updates the global current_pose and prints the coordinates.
    """
    global current_pose
    current_pose = pose
    print(f"Pose: x={pose.x:.2f}, y={pose.y:.2f}, theta={pose.theta:.2f}")

def turtle_commander(): 
    """
    Initializes the ROS node, sets up the publisher and subscriber,
    and runs the main loop to send Twist messages.
    """
    # Initialize the node
    rospy.init_node('turtle_commander', anonymous=True) 
    
    # Publisher to send velocity commands to the turtle
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10) 
    
    # Subscriber to receive the turtle's current position (pose)
    rospy.Subscriber('/turtle1/pose', Pose, pose_callback) 
    
    # Set the loop rate to 10 Hz
    rate = rospy.Rate(10) 
    
    vel = Twist() 
    
    rospy.loginfo("Turtlesim Commander Node Initialized. Turtle will move in a gentle circle.")
    
    # Main loop that runs until the node is shut down
    while not rospy.is_shutdown(): 
        # Set linear velocity (forward movement)
        vel.linear.x = 0.2 
        vel.linear.y = 0 
        vel.linear.z = 0 
        
        # Set angular velocity (turning)
        vel.angular.x = 0 
        vel.angular.y = 0 
        vel.angular.z = 0.1 # Small positive turn rate
        
        # Publish the velocity command
        pub.publish(vel) 
        
        # Wait until the next loop iteration (enforcing the 10 Hz rate)
        rate.sleep()

if __name__ == '__main__': 
    try: 
        turtle_commander() 
    except rospy.ROSInterruptException: 
        # Handle exceptions when ROS shuts down the node
        pass
