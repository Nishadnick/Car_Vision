import cv2
import numpy as np
from picamera import PiCamera
from picamera.array import PiRGBArray
import time
#Working blu color
# Initialize the camera
camera = PiCamera()
camera.resolution = (640, 480)
camera.framerate = 30
rawCapture = PiRGBArray(camera, size=(640, 480))

# Allow the camera to warm up
time.sleep(0.1)

# Define the color range for detection (blue in this example)
lower_blue = np.array([100, 50, 50])
upper_blue = np.array([130, 255, 255])

# Capture frames from the camera
for frame in camera.capture_continuous(rawCapture, format="bgr", use_video_port=True):
    # Grab the raw NumPy array representing the image
    image = frame.array

    # Convert the image to the HSV color space
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Threshold the HSV image to get only the blue color
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Iterate through the contours and draw bounding boxes around blue regions
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 500:  # Adjust this value according to the size of the object you want to detect
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
            print("BLU detected")
        if area > 1000:
            print("LARGE AREA of BLUE ")

    # Display the original image
    cv2.imshow("Blue Detection", image)

    # Clear the stream for the next frame
    rawCapture.truncate(0)

    # Exit the loop if the 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Clean up
cv2.destroyAllWindows()
