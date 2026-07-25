import cv2

# Read the image
image = cv2.imread("Picture2.jpg")   # Change the extension if needed (.png, .jpeg)

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Display images
    cv2.imshow("Original Image", image)
    cv2.imshow("Grayscale Image", gray)

    # Save grayscale image
    cv2.imwrite("Picture2_Gray.jpg", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Image converted to grayscale successfully.")