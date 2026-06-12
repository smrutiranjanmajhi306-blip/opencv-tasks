import cv2

# Load image
img = cv2.imread("image.jpg")

# Check image loaded or not
if img is None:
    print("Image not found")

else:

    # Remove noise using Gaussian Blur
    blur = cv2.GaussianBlur(img, (5, 5), 0)

    # Get image size
    height, width, channels = img.shape

    # Calculate total pixels
    pixels = height * width

    print("Width =", width)
    print("Height =", height)
    print("Total Pixels =", pixels)

    # Show original image
    cv2.imshow("Original Image", img)

    # Show noise removed image
    cv2.imshow("Blur Image", blur)

    # Save output image
    cv2.imwrite("output.jpg", blur)

    cv2.waitKey(0)

    cv2.destroyAllWindows()