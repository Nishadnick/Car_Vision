#python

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

def stop_motors():
    # Stop all motors by setting GPIO pins low
    pi.write(MOTOR1_PIN1, pigpio.LOW)
    pi.write(MOTOR1_PIN2, pigpio.LOW)
    pi.write(MOTOR2_PIN1, pigpio.LOW)
    pi.write(MOTOR2_PIN2, pigpio.LOW)
    pi.write(MOTOR3_PIN1, pigpio.LOW)
    pi.write(MOTOR3_PIN2, pigpio.LOW)
    pi.write(MOTOR4_PIN1, pigpio.LOW)
    pi.write(MOTOR4_PIN2, pigpio.LOW)

def move_forward():
    # Move forward by setting appropriate GPIO pins high and low
    pi.write(MOTOR1_PIN1, pigpio.HIGH)
    pi.write(MOTOR1_PIN2, pigpio.LOW)
    pi.write(MOTOR2_PIN1, pigpio.HIGH)
    pi.write(MOTOR2_PIN2, pigpio.LOW)
    pi.write(MOTOR3_PIN1, pigpio.HIGH)
    pi.write(MOTOR3_PIN2, pigpio.LOW)
    pi.write(MOTOR4_PIN1, pigpio.HIGH)
    pi.write(MOTOR4_PIN2, pigpio.LOW)

def turn_left():
    # Turn left by setting appropriate GPIO pins high and low
    pi.write(MOTOR1_PIN1, pigpio.LOW)
    pi.write(MOTOR1_PIN2, pigpio.HIGH)
    pi.write(MOTOR2_PIN1, pigpio.HIGH)
    pi.write(MOTOR2_PIN2, pigpio.LOW)
    pi.write(MOTOR3_PIN1, pigpio.LOW)
    pi.write(MOTOR3_PIN2, pigpio.HIGH)
    pi.write(MOTOR4_PIN1, pigpio.HIGH)
    pi.write(MOTOR4_PIN2, pigpio.LOW)

def turn_right():
    # Turn right by setting appropriate GPIO pins high and low
    pi.write(MOTOR1_PIN1, pigpio.HIGH)
    pi.write(MOTOR1_PIN2, pigpio.LOW)
    pi.write(MOTOR2_PIN1, pigpio.LOW)
    pi.write(MOTOR2_PIN2, pigpio.HIGH)
    pi.write(MOTOR3_PIN1, pigpio.HIGH)
    pi.write(MOTOR3_PIN2, pigpio.LOW)
    pi.write(MOTOR4_PIN1, pigpio.LOW)
    pi.write(MOTOR4_PIN2, pigpio.HIGH)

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
            turn_right()
            
        # Check if blue color is detected
        elif len(blue_contours) > 0:
            print("Blue color detected. Turning left.")
            # Perform the action for turning left
            turn_left()
            
        else:
            print("No color detected. Moving forward.")
            # Perform the action for moving forward
            move_forward()
        
        # Sleep for a short duration
        time.sleep(0.1)

finally:
    # Stop the motors
    stop_motors()
    pi.stop()

In this updated code, four separate functions are added to control the motors: stop_motors(), move_forward(), turn_left(), and turn_right(). These functions set the appropriate GPIO pins of the L293D Motor Driver Shield to control the movement of the car. The stop_motors() function sets all motor GPIO pins to a low state, effectively stopping the motors. The move_forward(), turn_left(), and turn_right() functions set the GPIO pins to appropriate high and low states to achieve the desired movement.

Remember to connect the appropriate GPIO pins of the Raspberry Pi to the L293D Motor Driver Shield according to your setup. Adjust the pin numbers in the code accordingly to match your wiring configuration.

Additionally, ensure that you have installed the necessary libraries: pigpio, picamera, and OpenCV (cv2 module). You can install them using the following commands:

pip install pigpio
pip install picamera
pip install opencv-python

Make sure to run the code with sufficient privileges (e.g., using sudo) to access the GPIO pins on the Raspberry Pi.
