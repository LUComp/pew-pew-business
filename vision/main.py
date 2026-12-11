
import cv2
import serial
import time

# Arduino configuration
ARDUINO_PORT = "COM3"
BAUD_RATE = 115200

# Webcam configuration
CAMERA_INDEX = 1

# Small movements for testing (32 half-steps)
commands = {
    ord('w'): b'P0,T256\n',
    ord('s'): b'P0,T-256\n',
    ord('a'): b'P-256,T0\n',
    ord('d'): b'P256,T0\n',
    ord('h'): b'h',
    ord(' '): b' '
}

arduino = None
camera = None

try:
    # Connect to Arduino
    print("Connecting to Arduino...")

    arduino = serial.Serial(
        ARDUINO_PORT,
        BAUD_RATE,
        timeout=0.1
    )

    # Arduino resets when serial connection opens
    time.sleep(2)
    arduino.reset_input_buffer()

    print("Arduino connected!")

    # Connect to webcam
    print("Opening webcam...")

    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        raise RuntimeError("Could not open webcam")

    print("Webcam connected!")
    print("Controls: W/A/S/D, H = home, SPACE = stop, Q = quit")

    while True:
        # Capture camera frame
        success, frame = camera.read()

        if not success:
            print("Could not read camera frame")
            break

        # Display instructions on the image
        cv2.putText(
            frame,
            "WASD: Move | H: Home | SPACE: Stop | Q: Quit",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2
        )

        cv2.imshow("Camera Tracking System", frame)

        # Read keyboard input
        key = cv2.waitKey(1) & 0xFF

        if key in (ord('q'), ord('Q')):
            break

        # Send motor commands
        if key in commands:
            arduino.write(commands[key])
            print("Sent:", commands[key])

        # Read Arduino responses
        while arduino.in_waiting:
            response = arduino.readline().decode(
                errors="ignore"
            ).strip()

            if response:
                print("Arduino:", response)

finally:
    # Release camera
    if camera is not None:
        camera.release()

    # Close serial connection
    if arduino is not None and arduino.is_open:
        arduino.close()

    cv2.destroyAllWindows()

    print("System stopped.")
