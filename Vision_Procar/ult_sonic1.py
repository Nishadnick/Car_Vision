import RPi.GPIO as GPIO
import time

# Set the GPIO mode
GPIO.setmode(GPIO.BCM)

# Define GPIO pins
TRIG = 17
ECHO = 27

# Set up the GPIO pins
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def measure_distance():
    # Set the trigger pin to HIGH for 10 microseconds
    GPIO.output(TRIG, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TRIG, GPIO.LOW)
    
    # Wait for the echo pin to go HIGH
    while GPIO.input(ECHO) == GPIO.LOW:
        pulse_start = time.time()
        
    # Wait for the echo pin to go LOW
    while GPIO.input(ECHO) == GPIO.HIGH:
        pulse_end = time.time()
    
    # Calculate the duration of the pulse
    pulse_duration = pulse_end - pulse_start
    
    # Calculate the distance (speed of sound is 34300 cm/s)
    distance = pulse_duration * 34300 / 2
    
    return distance

try:
    while True:
        dist = measure_distance()
        print("Distance: {:.2f} cm".format(dist))
        time.sleep(1)

except KeyboardInterrupt:
    print("Measurement stopped by user")
    GPIO.cleanup()
