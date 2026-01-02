import time
import pigpio
import picamera
import cv2

# Motor GPIO pins
MOTOR1_PIN1 = 17
MOTOR1_PIN2 = 18
MOTOR2_PIN1 = 27
MOTOR2_PIN2 = 22
MOTOR3_PIN1 = 23
MOTOR3_PIN2 = 24
MOTOR4_PIN1 = 25
MOTOR4_PIN2 = 4

# Color thresholds
RED_LOW = (0, 0, 120)
RED_HIGH = (10, 255, 255)
BLUE_LOW = (100, 0, 0)
BLUE_HIGH = (255, 255, 100)

# Initialize pigpio
pi = pigpio.pi()

# Initialize the motors
pi.set_mode(MOTOR1_PIN1, pigpio.OUTPUT)
pi.set_mode(MOTOR1_PIN2, pigpio.OUTPUT)
pi.set_mode(MOTOR2_PIN1, pigpio.OUTPUT)
pi.set_mode(MOTOR2_PIN2, pigpio.OUTPUT)
pi.set_mode(MOTOR3_PIN1, pigpio.OUTPUT)
pi.set_mode(MOTOR3_PIN2, pigpio.OUTPUT)
pi.set_mode(MOTOR4_PIN1, pigpio.OUTPUT)
pi.set_mode(MOTOR4_PIN2, pigpio.OUTPUT)

# Initialize the camera
camera = picamera.PiCamera()

try:
    while True:
        # Capture an image from the camera
        camera.capture('image.jpg')
        
        # Load the image
        image = cv2.imread('image.jpg')
        
        # Convert the image to the HSV color space
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Threshold the image for red color
        red_mask = cv2.inRange(hsv, RED_LOW, RED_HIGH)
        
        # Threshold the image for blue color
        blue_mask = cv2.inRange(hsv, BLUE_LOW, BLUE_HIGH)
        
        # Find contours for red and blue regions
        red_contours, _ = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        blue_contours, _ = cv2.findContours(blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Check if red color is detected
        if len(red_contours) > 0:
            print("Red color detected. Turning right.")
            # Perform the action for turning right
            # Set motor GPIO pins to appropriate values
            
        # Check if blue color is detected
        elif len(blue_contours) > 0:
            print("Blue color detected. Turning left.")
            # Perform the action for turning left
            # Set motor GPIO pins to appropriate values
            
        else:
            print("No color detected. Moving forward.")
            # Perform the action for moving forward
            # Set motor GPIO pins to appropriate values
        
        # Sleep for a short duration
        time.sleep(0.1)

finally:
    # Stop the motors
    pi.stop()
