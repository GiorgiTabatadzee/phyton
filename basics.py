import cv2

# Open the default camera (usually the built-in webcam)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    # Read a frame from the camera
    ret, frame = cap.read()

    # If frame not read correctly, exit
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    # Show the frame in a window
    cv2.imshow('Camera', frame)

    # Break loop if 'q' is pressed
    if cv2.waitKey(1) == ord('q'):
        break

# Release the camera and close all windows
cap.release()
cv2.destroyAllWindows()
