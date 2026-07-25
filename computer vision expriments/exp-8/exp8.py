import cv2

# Read the image
image = cv2.imread("Photo1.jpg")

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Enlarge the image (2x)
    bigger = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # Reduce the image (0.5x)
    smaller = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

    # Display the images
    cv2.imshow("Original Image", image)
    cv2.imshow("Bigger Image", bigger)
    cv2.imshow("Smaller Image", smaller)

    # Save the resized images
    cv2.imwrite("Photo1_Bigger.jpg", bigger)
    cv2.imwrite("Photo1_Smaller.jpg", smaller)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image scaled successfully!")