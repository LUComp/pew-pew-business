
import cv2

# Open the webcam
CAMERA_INDEX = 1

camera = cv2.VideoCapture(CAMERA_INDEX)

if not camera.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Webcam connected!")
print("Press Q to close the camera window.")

while True:
    # Capture a frame
    success, frame = camera.read()

    if not success:
        print("Error: Could not read camera frame.")
        break

    # Display the frame
    cv2.imshow("USB Webcam", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
camera.release()
cv2.destroyAllWindows()

print("Camera disconnected.")
