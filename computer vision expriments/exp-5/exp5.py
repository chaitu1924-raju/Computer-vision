import cv2
import numpy as np

# Read the image
image = cv2.imread("Picture6.jpg")

# Check if the image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Create a 5x5 kernel
    kernel = np.ones((5, 5), np.uint8)

    # Erode the image
    eroded = cv2.erode(image, kernel, iterations=1)

    # Display the original and eroded images
    cv2.imshow("Original Image", image)
    cv2.imshow("Eroded Image", eroded)

    # Save the eroded image
    cv2.imwrite("Picture6_Eroded.jpg", eroded)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image eroded successfully!")