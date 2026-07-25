import cv2

# Read the image
image = cv2.imread("Photo1.jpg")

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Rotate 90° clockwise
    clockwise = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

    # Rotate 90° counter-clockwise
    counter_clockwise = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display the images
    cv2.imshow("Original Image", image)
    cv2.imshow("Clockwise Rotation", clockwise)
    cv2.imshow("Counter Clockwise Rotation", counter_clockwise)

    # Save the rotated images
    cv2.imwrite("Photo1_Clockwise.jpg", clockwise)
    cv2.imwrite("Photo1_CounterClockwise.jpg", counter_clockwise)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image rotated successfully!")
    