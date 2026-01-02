#BASIC

import RPi.GPIO as GPIO
import time

# Motor GPIO pins
MOTOR_ENA = 17
MOTOR_IN1 = 27
MOTOR_IN2 = 22
MOTOR_ENB = 18
MOTOR_IN3 = 23
MOTOR_IN4 = 24

# Set GPIO mode
GPIO.setmode(GPIO.BCM)

# Initialize the motor pins
GPIO.setup(MOTOR_ENA, GPIO.OUT)
GPIO.setup(MOTOR_IN1, GPIO.OUT)
GPIO.setup(MOTOR_IN2, GPIO.OUT)
GPIO.setup(MOTOR_ENB, GPIO.OUT)
GPIO.setup(MOTOR_IN3, GPIO.OUT)
GPIO.setup(MOTOR_IN4, GPIO.OUT)

# Set initial motor states
GPIO.output(MOTOR_ENA, GPIO.LOW)
GPIO.output(MOTOR_IN1, GPIO.LOW)
GPIO.output(MOTOR_IN2, GPIO.LOW)
GPIO.output(MOTOR_ENB, GPIO.LOW)
GPIO.output(MOTOR_IN3, GPIO.LOW)
GPIO.output(MOTOR_IN4, GPIO.LOW)

# Motor control functions
def stop_motors():
    GPIO.output(MOTOR_ENA, GPIO.LOW)
    GPIO.output(MOTOR_ENB, GPIO.LOW)

def move_forward():
    GPIO.output(MOTOR_IN1, GPIO.HIGH)
    GPIO.output(MOTOR_IN2, GPIO.LOW)
    GPIO.output(MOTOR_ENA, GPIO.HIGH)
    GPIO.output(MOTOR_IN3, GPIO.HIGH)
    GPIO.output(MOTOR_IN4, GPIO.LOW)
    GPIO.output(MOTOR_ENB, GPIO.HIGH)

def move_reverse():
    GPIO.output(MOTOR_IN1, GPIO.LOW)
    GPIO.output(MOTOR_IN2, GPIO.HIGH)
    GPIO.output(MOTOR_ENA, GPIO.HIGH)
    GPIO.output(MOTOR_IN3, GPIO.LOW)
    GPIO.output(MOTOR_IN4, GPIO.HIGH)
    GPIO.output(MOTOR_ENB, GPIO.HIGH)

def turn_left():
    GPIO.output(MOTOR_IN1, GPIO.LOW)
    GPIO.output(MOTOR_IN2, GPIO.HIGH)
    GPIO.output(MOTOR_ENA, GPIO.HIGH)
    GPIO.output(MOTOR_IN3, GPIO.HIGH)
    GPIO.output(MOTOR_IN4, GPIO.LOW)
    GPIO.output(MOTOR_ENB, GPIO.HIGH)

def turn_right():
    GPIO.output(MOTOR_IN1, GPIO.HIGH)
    GPIO.output(MOTOR_IN2, GPIO.LOW)
    GPIO.output(MOTOR_ENA, GPIO.HIGH)
    GPIO.output(MOTOR_IN3, GPIO.LOW)
    GPIO.output(MOTOR_IN4, GPIO.HIGH)
    GPIO.output(MOTOR_ENB, GPIO.HIGH)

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
