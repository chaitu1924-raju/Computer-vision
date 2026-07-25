import cv2

# Read the image
image = cv2.imread("Picture3.jpg")

# Check if the image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Apply Gaussian Blur
    blurred = cv2.GaussianBlur(image, (15, 15), 0)

    # Display the original and blurred images
    cv2.imshow("Original Image", image)
    cv2.imshow("Gaussian Blurred Image", blurred)

    # Save the blurred image
    cv2.imwrite("Picture3_Blur.jpg", blurred)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Gaussian Blur applied successfully!")