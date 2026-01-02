import cv2
import numpy as np
from picamera import PiCamera
from picamera.array import PiRGBArray
import time
# yey this works
# Initialize the camera
camera = PiCamera()
camera.resolution = (640, 480)
camera.framerate = 30
rawCapture = PiRGBArray(camera, size=(640, 480))

# Allow the camera to warm up
time.sleep(0.1)

#here we should add the motor start logic


# Define the color range for detection (red in this example)
lower_red1 = np.array([0, 50, 50])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([170, 50, 50])
upper_red2 = np.array([180, 255, 255])

# Capture frames from the camera
for frame in camera.capture_continuous(rawCapture, format="bgr", use_video_port=True):
    # Grab the raw NumPy array representing the image
    image = frame.array

    # Convert the image to the HSV color space
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Threshold the HSV image to get only the red color
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)

    # Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    count=1
    # Iterate through the contours and draw bounding boxes around red regions
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 500:  # Adjust this value according to the size of the object you want to detect
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
        if area > 1000:						#this could be the place where we are getting the colour detected
            print("GETTING RED")
            count=count+1
            print(count)					

#this won't be the place where we can stably get the increasing count, 
#count will get restarted and because it might be going and coming back to and fro from the loop.
           
    # Display the original image
    cv2.imshow("Red Detection", image)
#Potentially bigger area detected here, so this is the place where it will turn RIGHT, 
#Similarly, if it detectec blue then it will turn LEFT
    # Clear the stream for the next frame
    rawCapture.truncate(0)

    # Exit the loop if the 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Clean up
cv2.destroyAllWindows()



#write code for raspberry pi 4b using python with pigpio library, where we are running 4 motors in the formation of the 4 wheels of a car, 2 on the left and 2 on the right, the setup also has image processing in the form of red colour recognition and blue colour recognition, image processing will be done by raspberry pi camera rev1.3. so when this car moves, it is also trying to detect these red or blue colours, when it detects blue colour, it will turn left, when it detects red colour, it will turn right. 
