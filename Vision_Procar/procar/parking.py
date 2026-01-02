#

    Install the pigpio library:
    Before using pigpio, make sure you have it installed on your Raspberry Pi. If it's not installed, you can install it using the following command:

    pip install pigpio

    Import the necessary libraries:

python

import pigpio
import time

    Initialize the pigpio library and set the pin modes:

python

pi = pigpio.pi()

# GPIO pins
GPIO_TRIGGER = 18
GPIO_ECHO = 24
GPIO_PWM_LED = 19
MOTOR_CPIN = 17
MOTOR_APIN = 27
MOTOR_ENABLE = 22
BUZZER = 23

# Set pin modes
pi.set_mode(GPIO_TRIGGER, pigpio.OUTPUT)
pi.set_mode(GPIO_ECHO, pigpio.INPUT)
pi.set_mode(GPIO_PWM_LED, pigpio.OUTPUT)
pi.set_mode(MOTOR_CPIN, pigpio.OUTPUT)
pi.set_mode(MOTOR_APIN, pigpio.OUTPUT)
pi.set_mode(MOTOR_ENABLE, pigpio.OUTPUT)
pi.set_mode(BUZZER, pigpio.OUTPUT)

    Define the distance calculation function:

python

def distU():
    # Ultraosnic Trigger with 10 uSec
    pi.write(GPIO_TRIGGER, 1)
    time.sleep(0.00001)
    pi.write(GPIO_TRIGGER, 0)

    # Save StartTime
    while pi.read(GPIO_ECHO) == 0:
        StartTime = time.time()

    # Save time of arrival
    while pi.read(GPIO_ECHO) == 1:
        StopTime = time.time()

    TimeElapsed = StopTime - StartTime
    dist = (TimeElapsed * 34300) / (2.0 * 1000000)
    print("distance = %f" % dist)
    time.sleep(0.5)

    Define the park_mode() function:

python

def park_mode():
    pi.write(BUZZER, 0)
    pi.set_PWM_dutycycle(MOTOR_CPIN, 0)
    pi.write(MOTOR_APIN, 0)
    pi.write(MOTOR_ENABLE, 1)
    pi.set_PWM_dutycycle(GPIO_PWM_LED, 0)

    display = "DISTANCE : NONE "

    clcd = lcdInit(ROW, COL, PIN_MODE, RS, E, D4, D5, D6, D7, 0, 0, 0, 0)

    lcdPosition(clcd, 0, 0)
    lcdPuts(clcd, "  STATUS : PARK ")
    lcdPosition(clcd, 0, 1)
    lcdPuts(clcd, display)

    time.sleep(2)

    while True:
        distU()
        new_dist = dist * 100
        if new_dist > 1023:
            new_dist = 1023
        elif new_dist < 2.5:
            new_dist = 0
        pi.set_PWM_dutycycle(GPIO_PWM_LED, 1023 - int(new_dist))
        print("Intensity = %.3lf" % (1023 - new_dist))

        str_dist = "%.3lf" % dist
        for i in range(4):
            display = display[:11 + i] + str_dist[i] + display[12 + i:]

        lcdPosition(clcd, 0, 1)
        lcdPuts(clcd, display)

        if dist < 3.5 or dist > 1000:
            lcdPosition(clcd, 0, 0)
            lcdPuts(clcd, "STATUS : STOP   ")
            lcdPosition(clcd, 0, 1)
            lcdPuts(clcd, "   CAR PARKED   ")

            pi.set_PWM_dutycycle(MOTOR_CPIN, 0)
            pi.set_PWM_dutycycle(GPIO_PWM_LED, 2000)
            pi.write(BUZZER, 1)

            break

    print("Parked SUCCESSFULLY ..")
    time.sleep(2)

    lcdPosition(clcd, 0, 0)
    lcdPuts(clcd, "   TURNING OFF  ")
    lcdPosition(clcd, 0, 1)
    lcdPuts(clcd, "     ENGINE     ")

    time.sleep(2)

    pi.set_PWM_dutycycle(GPIO_PWM_LED, 0)
    pi.write(BUZZER, 0)
    lcdClear(clcd)

    print("Engine OFF..")

Note: In the given code, there is a reference to an lcdInit() function, which seems to be a custom function. Make sure you have the necessary functions for the LCD display and modify the code accordingly to include the correct library and function calls for your specific LCD setup.
