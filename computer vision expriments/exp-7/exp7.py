import cv2

# Open the webcam (0 = default camera)
cap = cv2.VideoCapture(0)

# Check if webcam is opened
if not cap.isOpened():
    print("Error: Cannot open webcam!")
else:
    print("Press:")
    print("N - Normal Speed")
    print("S - Slow Motion")
    print("F - Fast Motion")
    print("Q - Quit")

    delay = 30  # Normal speed

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Failed to capture frame.")
            break

        # Display the webcam video
        cv2.imshow("Webcam Video", frame)

        # Control playback speed
        key = cv2.waitKey(delay) & 0xFF

        if key == ord('s'):      # Slow Motion
            delay = 100
        elif key == ord('f'):    # Fast Motion
            delay = 10
        elif key == ord('n'):    # Normal Speed
            delay = 30
        elif key == ord('q'):    # Quit
            break

    cap.release()
    cv2.destroyAllWindows()