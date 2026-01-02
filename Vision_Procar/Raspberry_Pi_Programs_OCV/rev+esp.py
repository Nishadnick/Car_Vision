import cv2
from picamera import PiCamera
from picamera.array import PiRGBArray
import urllib.request
import time
import numpy

def start_raspberry_pi_camera():
    # Initialize the Raspberry Pi camera
    camera = PiCamera()
    camera.resolution = (640, 480)
    camera.framerate = 20
    rawCapture = PiRGBArray(camera, size=(640, 480))
    
    # Allow the camera to warm up
    time.sleep(0.1)
    
    # Capture frames from the camera
    for frame in camera.capture_continuous(rawCapture, format="bgr", use_video_port=True):
        # Grab the raw NumPy array representing the image
        image = frame.array
        
        # Display the image
        cv2.imshow("Raspberry Pi Camera", image)
        
        # Clear the stream for the next frame
        rawCapture.truncate(0)
        
        # Exit the loop if the 'q' key is pressed
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    
    # Clean up
    cv2.destroyAllWindows()

def start_esp32cam_camera():
    # Set the URL of the ESP32-CAM video feed
    #url = 'http://<ESP32_CAM_IP_ADDRESS>/stream'
    #url = 'http://192.168.43.236:81/stream'
    url = 'http://192.168.222.236:81/stream'

    # Create a VideoCapture object
    cap = cv2.VideoCapture(url)

    # Check if the video capture object is successfully opened
    if not cap.isOpened():
        print('Failed to open video feed.')
        exit()

    # Read and display video frames
    while True:
        ret, frame = cap.read()
        if not ret:
            print('Failed to receive frame.')
            break
    
        # Display the frame
        cv2.imshow('ESP32-CAM Video Feed', frame)
    
        # Press 'q' to exit the program
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the video capture object and close the OpenCV windows
    cap.release()

# Menu loop
while True:
    print("Camera Selection:")
    print("1. Raspberry Pi Camera")
    print("2. ESP32-CAM Camera")
    print("0. Exit")
    choice = input("Enter your choice: ")
    
    if choice == "1":
        start_raspberry_pi_camera()
    elif choice == "2":
        start_esp32cam_camera()
    elif choice == "0":
        break
    else:
        print("Invalid choice. Please try again.\n")

print("Exiting the program.")
