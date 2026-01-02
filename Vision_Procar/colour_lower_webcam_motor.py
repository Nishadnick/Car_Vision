import cv2

# Create a VideoCapture object to read frames from the camera
cap = cv2.VideoCapture(0)

# Set the minimum contour area threshold for significant detection
min_contour_area = 1000

# Get the frame dimensions
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Set the height of the lower 2/3rd of the frame
lower_height = int(frame_height * 1 / 3)

# Set up a loop to capture and process frames
while True:
    # Read a frame from the camera
    ret, frame = cap.read()

    # Extract the lower 2/3rd of the frame
    lower_frame = frame[lower_height:, :]

    # Convert the frame to HSV color space
    hsv_frame = cv2.cvtColor(lower_frame, cv2.COLOR_BGR2HSV)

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

    # Process red color contours
    for contour in contours_red:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(lower_frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(frame, f"Red: {area}", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
            # Perform action for red color
            print("Red color detected")
            # Add your action for red color here
            # ...

    # Process green color contours
    for contour in contours_green:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(lower_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"Green: {area}", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            # Perform action for green color
            print("Green color detected")
            # Add your action for green color here
            # ...

    # Process blue color contours
    for contour in contours_blue:
        area = cv2.contourArea(contour)
        if area > min_contour_area:
            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(lower_frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(frame, f"Blue: {area}", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            # Perform action for blue color
            print("Blue color detected")
            # Add your action for blue color here
            # ...

    # Display the frame
    cv2.imshow("Color Detection", frame)

    # Exit the loop if 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources and close the OpenCV window
cap.release()
cv2.destroyAllWindows()
