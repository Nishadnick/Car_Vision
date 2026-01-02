import pigpio
import time

# Set the GPIO pin for the signal
GPIO_TRIGGER = 17
GPIO_ECHO = 27

# Set up the pigpio library
pi = pigpio.pi()

def measure_distance():
    # Set the trigger pin to HIGH for 10 microseconds
    pi.write(GPIO_TRIGGER, 1)
    time.sleep(0.00001)
    pi.write(GPIO_TRIGGER, 0)

    # Wait for the echo pin to go HIGH
    start = time.time()
    while pi.read(GPIO_ECHO) == 0:
        start = time.time()

    # Wait for the echo pin to go LOW
    stop = time.time()
    while pi.read(GPIO_ECHO) == 1:
        stop = time.time()

    # Calculate the duration of the pulse
    duration = stop - start

    # Calculate the distance (speed of sound is 34300 cm/s)
    distance = duration * 34300 / 2

    return distance

try:
    while True:
        dist = measure_distance()
        print("Distance: {:.2f} cm".format(dist))
        time.sleep(1)

except KeyboardInterrupt:
    print("Measurement stopped by user")
    pi.stop()

