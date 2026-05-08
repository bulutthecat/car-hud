import pigpio
import time
import sys

# Configuration
PWM_PIN = 12

# SparkMax PWM values in microseconds
PULSE_REVERSE_FULL = 1000
PULSE_NEUTRAL = 1500
PULSE_FORWARD_FULL = 2000

# Set your target speed here (1500 is stop, 1600 is slow forward)
# Do not jump straight to 2000! Start low (e.g., 1550 or 1600) to test.
TARGET_SPEED = 1550 

def main():
    # Connect to the pigpio daemon
    pi = pigpio.pi()
    
    if not pi.connected:
        print("Error: Could not connect to pigpio daemon.")
        print("Please run 'sudo pigpiod' in the terminal first.")
        sys.exit(1)

    print("Connected to Raspberry Pi hardware PWM.")

    try:
        # 1. Initialization / Arming
        # Motor controllers need to see a steady neutral signal before they will arm.
        print(f"Sending neutral signal ({PULSE_NEUTRAL} µs) to arm SparkMax...")
        pi.set_servo_pulsewidth(PWM_PIN, PULSE_NEUTRAL)
        time.sleep(2) # Give the SparkMax 2 seconds to recognize the neutral signal

        # 2. Run at Constant Speed
        print(f"Spinning NEO motor at {TARGET_SPEED} µs...")
        pi.set_servo_pulsewidth(PWM_PIN, TARGET_SPEED)

        # Keep the program running indefinitely until you press Ctrl+C
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        # Triggered when you press Ctrl+C
        print("\nKeyboard interrupt detected. Stopping...")

    finally:
        # 3. Safe Shutdown
        # ALWAYS send a neutral signal before quitting to stop the motor safely
        print("Stopping motor and cleaning up...")
        pi.set_servo_pulsewidth(PWM_PIN, PULSE_NEUTRAL)
        time.sleep(0.5)
        
        # Turn off the PWM signal entirely
        pi.set_servo_pulsewidth(PWM_PIN, 0)
        
        # Close the connection
        pi.stop()
        print("Done.")

if __name__ == "__main__":
    main()
