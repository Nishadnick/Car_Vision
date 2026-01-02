#python

import pigpio

count = 0

def drive_mode():
    ROW = 2
    COL = 16
    PIN_MODE = 0
    RS = 17
    E = 27
    D4 = 22
    D5 = 23
    D6 = 24
    D7 = 25
    LDR_LED = 5
    MOTOR_ENABLE = 6
    MOTOR_CPIN = 12
    MOTOR_APIN = 13
    GPIO_SERVO = 18

    pi = pigpio.pi()

    clcd = pi.lcd_init(ROW, COL, PIN_MODE, RS, E, D4, D5, D6, D7, 0, 0, 0, 0)

    pi.lcd_position(clcd, 0, 0)
    pi.lcd_puts(clcd, "    ENGINE ON   ")
    pi.lcd_position(clcd, 0, 1)
    pi.lcd_puts(clcd, "    HELLO BOSS  ")

    pi.delay(2000)

    pi.lcd_position(clcd, 0, 0)
    pi.lcd_puts(clcd, "  MODE : DRIVE  ")
    pi.lcd_position(clcd, 0, 1)
    pi.lcd_puts(clcd, "  CHOOSE  PATH  ")

    n = int(input("1. Path A\n2. Path B\n3. Path C\n4. Path D\n5. Path E\nSelect any path number from above: "))

    start = 150
    ptr = [[245, 45], [45, 245], [45, 45], [245, 245], [150, 150]]

    pi.set_mode(LDR_LED, pigpio.OUTPUT)
    pi.set_mode(MOTOR_ENABLE, pigpio.OUTPUT)
    pi.set_mode(MOTOR_CPIN, pigpio.PWM_OUTPUT)
    pi.set_mode(MOTOR_APIN, pigpio.OUTPUT)
    pi.set_mode(GPIO_SERVO, pigpio.PWM_OUTPUT)
    pi.set_PWM_range(GPIO_SERVO, 2000)
    pi.set_PWM_mode(GPIO_SERVO, pigpio.PWM_MODE_MS)
    pi.set_PWM_clock(GPIO_SERVO, 192)

    if 1 <= n <= 5:
        if n == 1:
            print("Path A contains 2 turns...\nIt goes straight for 10 meters, takes a right turn for 90 degrees, then goes straight and takes a left turn for 90 degrees, and goes straight for 10 meters and stops.")
            a = 0
            pi.lcd_position(clcd, 0, 1)
            pi.lcd_puts(clcd, "PATH A SELECTED.")
        elif n == 2:
            print("Path B contains 2 turns...\nIt goes straight for 10 meters, takes a right turn for 90 degrees, then goes straight and takes a right turn for 90 degrees, and goes straight for 10 meters and stops.")
            a = 1
            pi.lcd_position(clcd, 0, 1)
            pi.lcd_puts(clcd, "PATH B SELECTED.")
        elif n == 3:
            print("Path C contains 2 turns...\nIt goes straight for 10 meters, takes a left turn for 90 degrees, then goes straight and takes another left turn for 90 degrees, and goes straight for 10 meters and stops.")
            a = 2
            pi.lcd_position(clcd, 0, 1)
            pi.lcd_puts(clcd, "PATH C SELECTED.")
        elif n == 4:
            print("Path D contains 2 turns...\nIt goes straight for 10 meters, takes a right turn for 90 degrees, then goes straight and takes another right turn for 90 degrees, and goes straight for 10 meters and stops.")
            a = 3
            pi.lcd_position(clcd, 0, 1)
            pi.lcd_puts(clcd, "PATH D SELECTED.")
        elif n == 5:
            print("Path E goes straight for 50 meters and stops.")
            a = 4
            pi.lcd_position(clcd, 0, 1)
            pi.lcd_puts(clcd, "PATH E SELECTED.")

        pi.delay(5000)

        pi.write(MOTOR_ENABLE, 1)
        print("Setting motors to the initial position.")
        for i in range(1000):
            pi.set_PWM_dutycycle(GPIO_SERVO, 150)

        arr = ptr[a]

        pi.delay(2000)

        print("Starting motor...")
        pi.lcd_position(clcd, 0, 0)
        pi.lcd_puts(clcd, "PATH DIRECTIONS")
        pi.lcd_position(clcd, 0, 1)
        pi.lcd_puts(clcd, "GOES STRAIGHT...")

        for i in range(5000000):
            pi.set_PWM_dutycycle(GPIO_SERVO, 0)
            pi.write(MOTOR_APIN, 0)
            pi.set_PWM_dutycycle(MOTOR_CPIN, 2000)

        for j in range(2):
            pi.write(MOTOR_APIN, 0)
            if arr[j] > 150:
                pi.lcd_position(clcd, 0, 1)
                if n != 5:
                    pi.lcd_puts(clcd, "RIGHT & STRAIGHT")
                else:
                    pi.lcd_puts(clcd, "  GOES STRAIGHT ")
                for i in range(start, arr[j]):
                    pi.set_PWM_dutycycle(GPIO_SERVO, i)
                    pi.set_PWM_dutycycle(MOTOR_CPIN, 700)
                    pi.delay(20)
                for i in range(arr[j], start, -1):
                    pi.lcd_position(clcd, 0, 1)
                    pi.set_PWM_dutycycle(GPIO_SERVO, i)
                    pi.set_PWM_dutycycle(MOTOR_CPIN, 650)
                    pi.delay(10)
            else:
                pi.lcd_position(clcd, 0, 1)
                if n != 5:
                    pi.lcd_puts(clcd, "LEFT & STRAIGHT ")
                else:
                    pi.lcd_puts(clcd, "  GOES STRAIGHT ")
                for i in range(start, arr[j], -1):
                    pi.set_PWM_dutycycle(GPIO_SERVO, i)
                    pi.set_PWM_dutycycle(MOTOR_CPIN, 700)
                    pi.delay(20)
                for i in range(arr[j], start):
                    pi.lcd_position(clcd, 0, 1)
                    pi.set_PWM_dutycycle(GPIO_SERVO, i)
                    pi.set_PWM_dutycycle(MOTOR_CPIN, 650)
                    pi.delay(10)

            for i in range(5000000):
                pi.set_PWM_dutycycle(GPIO_SERVO, 0)
                pi.set_PWM_dutycycle(MOTOR_CPIN, 2000)

        pi.set_PWM_dutycycle(MOTOR_CPIN, 0)
        pi.write(MOTOR_ENABLE, 0)

        pi.lcd_position(clcd, 0, 0)
        pi.lcd_puts(clcd, "  MODE : STOP   ")
        pi.lcd_position(clcd, 0, 1)
        pi.lcd_puts(clcd, " DEST ARRIVED. ")
        print("You have reached the location.")
    else:
        pi.lcd_position(clcd, 0, 0)
        pi.lcd_puts(clcd, "  MODE : NONE   ")
        pi.lcd_position(clcd, 0, 1)
        pi.lcd_puts(clcd, "  WRONG INPUT.  ")
        print("Wrong input chosen.")


def rc_time(pin_to_circuit):
    global count
    count = 0
    pi.set_mode(pin_to_circuit, pigpio.OUTPUT)
    pi.write(pin_to_circuit, pigpio.LOW)
    pi.delay(50)

    pi.set_mode(pin_to_circuit, pigpio.INPUT)

    while pi.read(pin_to_circuit) == pigpio.LOW:
        count += 1

Please note that this code assumes you have the pigpio library installed and running on your system. Make sure to set up the necessary connections and pins according to your hardware setup.
