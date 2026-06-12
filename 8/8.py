import cv2

# Operation 1: Loading the image
frame = cv2.imread("image.jpg")
# Operation 2: Converting color space
gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# Operation 3: Drawing a bounding box
cv2.rectangle(gray_frame, (10, 10), (100, 100), (0, 255, 0), 3)
# Operation 4: Displaying the result
cv2.imshow("Robot Vision", gray_frame)
cv2.waitKey(1)
# A → False (OpenCV loads images in BGR format by default not in RGB)
# B → True (gray_frame is a single-channel grayscale image, so rectangle will not appear green )
# C → True (cv2.waitKey(1) waits only 1 millisecond and the window closes immediately)
# D → False ((10,10) and (100,100) are top-left and bottom-right coordinates, not center and width-height)

# correct ans: B and C