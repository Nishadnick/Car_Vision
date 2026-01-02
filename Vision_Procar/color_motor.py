#python AUTO
import time
import pigpio
import picamera
import cv2

# Motor GPIO pins
LEFT_MOTOR_EN = 17
LEFT_MOTOR_IN1 = 27
LEFT_MOTOR_IN2 = 22
RIGHT_MOTOR_EN = 18
RIGHT_MOTOR_IN1 = 23
RIGHT_MOTOR_IN2 = 24

# Color thresholds
RED_LOW = (0, 0, 120)
RED_HIGH = (10, 255, 255)
BLUE_LOW = (100, 0, 0)
BLUE_HIGH = (255, 255, 100)

# Initialize pigpio
pi = pigpio.pi()

# Initialize the motors
pi.set_mode(LEFT_MOTOR_EN, pigpio.OUTPUT)
pi.set_mode(LEFT_MOTOR_IN1, pigpio.OUTPUT)
pi.set_mode(LEFT_MOTOR_IN2, pigpio.OUTPUT)
pi.set_mode(RIGHT_MOTOR_EN, pigpio.OUTPUT)
pi.set_mode(RIGHT_MOTOR_IN1, pigpio.OUTPUT)
pi.set_mode(RIGHT_MOTOR_IN2, pigpio.OUTPUT)

# Initialize the camera
camera = picamera.PiCamera()

def stop_motors():
    # Stop all motors by setting enable pins low
    pi.write(LEFT_MOTOR_EN, pigpio.LOW)
    pi.write(RIGHT_MOTOR_EN, pigpio.LOW)

def move_forward():
    # Move forward by setting appropriate GPIO pins high and low
    pi.write(LEFT_MOTOR_IN1, pigpio.HIGH)
    pi.write(LEFT_MOTOR_IN2, pigpio.LOW)
    pi.write(RIGHT_MOTOR_IN1, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_IN2, pigpio.LOW)
    pi.write(LEFT_MOTOR_EN, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_EN, pigpio.HIGH)

def turn_left():
    # Turn left by setting appropriate GPIO pins high and low
    pi.write(LEFT_MOTOR_IN1, pigpio.LOW)
    pi.write(LEFT_MOTOR_IN2, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_IN1, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_IN2, pigpio.LOW)
    pi.write(LEFT_MOTOR_EN, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_EN, pigpio.HIGH)

def turn_right():
    # Turn right by setting appropriate GPIO pins high and low
    pi.write(LEFT_MOTOR_IN1, pigpio.HIGH)
    pi.write(LEFT_MOTOR_IN2, pigpio.LOW)
    pi.write(RIGHT_MOTOR_IN1, pigpio.LOW)
    pi.write(RIGHT_MOTOR_IN2, pigpio.HIGH)
    pi.write(LEFT_MOTOR_EN, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_EN, pigpio.HIGH)

try:
    # Start the camera preview
    camera.start_preview()
    time.sleep(2)  # Allow the camera to warm up
    
    while True:
        # Capture an image from the camera
        image = picamera.array.PiRGBArray(camera)
        camera.capture(image, 'bgr')
        image = image.array
        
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
    # Stop the camera preview
    camera.stop_preview()
