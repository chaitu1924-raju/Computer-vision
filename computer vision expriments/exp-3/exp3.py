import cv2

# Read the image
image = cv2.imread("Picture4.jpg")

# Check if the image is loaded
if image is None:
    print("Error: Image not found!")
else:
    # Convert the image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect edges using the Canny function
    edges = cv2.Canny(gray, 100, 200)

    # Display the original and edge-detected images
    cv2.imshow("Original Image", image)
    cv2.imshow("Outline using Canny", edges)

    # Save the output image
    cv2.imwrite("Picture4_Canny.jpg", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Outline detected successfully!")