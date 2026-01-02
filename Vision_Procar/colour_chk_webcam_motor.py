import cv2
import numpy as np
import time
import pigpio
import picamera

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

# Create a VideoCapture object to read frames from the camera
cap = cv2.VideoCapture(0)

# Set the minimum contour area threshold for significant detection
min_contour_area = 3000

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

def move_reverse():
    # Move reverse by setting appropriate GPIO pins high and low
    pi.write(LEFT_MOTOR_IN1, pigpio.LOW)
    pi.write(LEFT_MOTOR_IN2, pigpio.HIGH)
    pi.write(RIGHT_MOTOR_IN1, pigpio.LOW)
    pi.write(RIGHT_MOTOR_IN2, pigpio.HIGH)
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


#try:
    # Start the camera preview
camera.start_preview()
time.sleep(2)  # Allow the camera to warm up
    
    
# Set up a loop to capture and process frames
while True:
    # Read a frame from the camera
    ret, frame = cap.read()

    # Convert the frame to HSV color space
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Set the color ranges for detection
    lower_red = (0, 50, 50)
    upper_red = (10, 255, 255)
    lower_green = (40, 50, 50)
    upper_green = (80, 255, 255)
    lower_blue = (94, 80, 2)
    upper_blue = (120, 255, 255)

    # Threshold the HSV frame to get color regions
    mask_red = cv2.inRange(hsv_frame, lower_red, upper_red)
    mask_green = cv2.inRange(hsv_frame, lower_green, upper_green)
    mask_blue = cv2.inRange(hsv_frame, lower_blue, upper_blue)

    # Find contours in the color masks
    contours_red, _ = cv2.findContours(mask_red, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours_green, _ = cv2.findContours(mask_green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours_blue, _ = cv2.findContours(mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Process red color contours
    for contour in contours_red:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(frame, f"Red: {area}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
            # Perform action for red color
            print("Red color detected")
            # Add your action for red color here
            # ...
            move_forward()
            time.sleep(5)
            turn_right()
            time.sleep(1)
            move_forward()
            time.sleep(5)

    # Process green color contours
    for contour in contours_green:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"Green: {area}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            # Perform action for green color
            print("Green color detected")
            # Add your action for green color here
            # ...
            move_forward()
            time.sleep(10)
            move_reverse()
            time.sleep(5)

    # Process blue color contours
    for contour in contours_blue:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(frame, f"Blue: {area}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            # Perform action for blue color
            print("Blue color detected")
            # Add your action for blue color here
            # ...
            move_forward()
            time.sleep(5)
            turn_left()
            time.sleep(1)
            move_forward()
            time.sleep(5)

    # Display the frame
    cv2.imshow("Color Detection", frame)

    # Exit the loop if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources and close the OpenCV window
cap.release()
cv2.destroyAllWindows()
