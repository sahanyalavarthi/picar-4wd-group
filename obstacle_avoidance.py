import picar_4wd as fc
import time
import random

# Configuration Constants
SPEED = 10          # Low power to prevent brownouts/crashes
SAFE_DISTANCE = 15   # Distance in cm to trigger avoidance
BACKUP_TIME = 1.0    # How long to reverse
TURN_TIME = 0.5      # Approximate time for a 90-degree turn

def main():
    try:
        print("Starting Obstacle Avoidance... Press Ctrl+C to stop.")
        
        while True:
            # 1. Get current distance from the front ultrasonic sensor
            dist = fc.get_distance()
            
            # Print distance for debugging (helpful for your lab report)
            print(f"Distance: {dist} cm")

            # 2. Check if an obstacle is too close
            # Note: -1 or -2 usually mean the sensor timed out (no object in range)
            if 0 < dist < SAFE_DISTANCE:
                print("!!! Obstacle Detected !!!")
                
                # A. Stop
                fc.stop()
                time.sleep(0.5)
                
                # B. Back up
                print("Backing up...")
                fc.backward(SPEED)
                time.sleep(BACKUP_TIME)
                fc.stop()
                
                # C. Choose a random direction (Left or Right)
                direction = random.choice(["LEFT", "RIGHT"])
                print(f"Turning {direction}...")
                
                if direction == "LEFT":
                    fc.turn_left(SPEED)
                else:
                    fc.turn_right(SPEED)
                
                time.sleep(TURN_TIME)
                fc.stop()
                
                print("Resuming forward motion...")
            
            else:
                # 3. If path is clear, move forward
                fc.forward(SPEED)

            # Small delay to prevent CPU over-usage
            time.sleep(0.1)

    except KeyboardInterrupt:
        # Emergency stop on Ctrl+C
        print("\nStopping car...")
        fc.stop()

if __name__ == "__main__":
    main()
