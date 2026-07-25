import cv2

# Read the video
cap = cv2.VideoCapture("video1.mp4")

# Check if the video is opened
if not cap.isOpened():
    print("Error: Cannot open video!")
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
            break

        cv2.imshow("Video", frame)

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