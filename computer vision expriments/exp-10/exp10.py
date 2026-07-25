import cv2
import numpy as np

# Read the image
image = cv2.imread("Photo1.jpg")

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Get image dimensions
    rows, cols = image.shape[:2]

    # Translation matrix
    # Move 100 pixels to the right and 50 pixels down
    M = np.float32([[1, 0, 100],
                    [0, 1, 50]])

    # Apply translation
    moved = cv2.warpAffine(image, M, (cols, rows))

    # Display the images
    cv2.imshow("Original Image", image)
    cv2.imshow("Moved Image", moved)

    # Save the moved image
    cv2.imwrite("Photo1_Moved.jpg", moved)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image moved successfully!")