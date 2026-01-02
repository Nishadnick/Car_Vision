#python

import RPi.GPIO as GPIO
import time

# Motor GPIO pins
#LEFT_MOTOR_EN = 17   #can be PWM
LEFT_MOTOR_IN1 = 27
LEFT_MOTOR_IN2 = 22
#RIGHT_MOTOR_EN = 18	#can be PWM
RIGHT_MOTOR_IN1 = 23
RIGHT_MOTOR_IN2 = 24

# Set GPIO mode
GPIO.setmode(GPIO.BCM)

# Initialize the motor pins
#GPIO.setup(LEFT_MOTOR_EN, GPIO.OUT)
GPIO.setup(LEFT_MOTOR_IN1, GPIO.OUT)
GPIO.setup(LEFT_MOTOR_IN2, GPIO.OUT)
#GPIO.setup(RIGHT_MOTOR_EN, GPIO.OUT)
GPIO.setup(RIGHT_MOTOR_IN1, GPIO.OUT)
GPIO.setup(RIGHT_MOTOR_IN2, GPIO.OUT)

# Set initial motor states
#GPIO.output(LEFT_MOTOR_EN, GPIO.LOW)
GPIO.output(LEFT_MOTOR_IN1, GPIO.LOW)
GPIO.output(LEFT_MOTOR_IN2, GPIO.LOW)
#GPIO.output(RIGHT_MOTOR_EN, GPIO.LOW)
GPIO.output(RIGHT_MOTOR_IN1, GPIO.LOW)
GPIO.output(RIGHT_MOTOR_IN2, GPIO.LOW)

# Motor control functions
def stop_motors():
    #GPIO.output(LEFT_MOTOR_EN, GPIO.LOW)
    #GPIO.output(RIGHT_MOTOR_EN, GPIO.LOW)
    
    GPIO.output(LEFT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(LEFT_MOTOR_IN2, GPIO.LOW)
    GPIO.output(RIGHT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(RIGHT_MOTOR_IN2, GPIO.LOW)

def move_forward():
    GPIO.output(LEFT_MOTOR_IN1, GPIO.HIGH)
    GPIO.output(LEFT_MOTOR_IN2, GPIO.LOW)
    #GPIO.output(LEFT_MOTOR_EN, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN1, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN2, GPIO.LOW)
    #GPIO.output(RIGHT_MOTOR_EN, GPIO.HIGH)

def move_reverse():
    GPIO.output(LEFT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(LEFT_MOTOR_IN2, GPIO.HIGH)
    #GPIO.output(LEFT_MOTOR_EN, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(RIGHT_MOTOR_IN2, GPIO.HIGH)
    #GPIO.output(RIGHT_MOTOR_EN, GPIO.HIGH)

def turn_left():
    GPIO.output(LEFT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(LEFT_MOTOR_IN2, GPIO.HIGH)
    #GPIO.output(LEFT_MOTOR_EN, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN1, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN2, GPIO.LOW)
    #GPIO.output(RIGHT_MOTOR_EN, GPIO.HIGH)

def turn_right():
    GPIO.output(LEFT_MOTOR_IN1, GPIO.HIGH)
    GPIO.output(LEFT_MOTOR_IN2, GPIO.LOW)
    #GPIO.output(LEFT_MOTOR_EN, GPIO.HIGH)
    GPIO.output(RIGHT_MOTOR_IN1, GPIO.LOW)
    GPIO.output(RIGHT_MOTOR_IN2, GPIO.HIGH)
    #GPIO.output(RIGHT_MOTOR_EN, GPIO.HIGH)

# Main program
try:
    while True:
        print("Select a path:")
        print("a. Path A")
        print("b. Path B")
        print("c. Path C")
        print("x. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == 'a':
            print("Path A selected")
            move_forward()
            time.sleep(5)
            stop_motors()
            turn_right()
            time.sleep(1)
            move_forward()
            time.sleep(5)
            stop_motors()
            turn_left()
            time.sleep(1)
            move_forward()
            time.sleep(5)
            stop_motors()
        
        elif choice == 'b':
            print("Path B selected")
            move_forward()
            time.sleep(5)
            stop_motors()
            turn_left()
            time.sleep(1)
            move_forward()
            time.sleep(5)
            stop_motors()
            turn_right()
            time.sleep(1)
            move_forward()
            time.sleep(5)
            stop_motors()
        
        elif choice == 'c':
            print("Path C selected")
            move_forward()
            time.sleep(5)
            stop_motors()
            time.sleep(1)
            move_forward()
            time.sleep(5)
            stop_motors()
            move_reverse()
            time.sleep(5)
            stop_motors()
        
        elif choice == 'x':
            print("Exiting program")
            break
        
        else:
            print("Invalid choice. Please try again.")

finally:
    # Clean up GPIO pins
    GPIO.cleanup()
