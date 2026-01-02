import cv2

# Create a VideoCapture object to read frames from the camera
cap = cv2.VideoCapture(0)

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

    # Check if red color is detected
    if len(contours_red) > 0:
        print("Red color detected")
        # Perform actions for red color
        # ...
        

    # Check if green color is detected
    if len(contours_green) > 0:
        print("Green color detected")
        # Perform actions for green color
        # ...

    # Check if blue color is detected
    if len(contours_blue) > 0:
        print("Blue color detected")
        # Perform actions for blue color
        # ...

    # Display the frame
    cv2.imshow("Color Detection", frame)

    # Exit the loop if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources and close the OpenCV window
cap.release()
cv2.destroyAllWindows()
