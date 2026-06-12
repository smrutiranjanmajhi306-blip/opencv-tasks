import cv2
import numpy as np

img = cv2.imread("image.jpg")

b, g, r = cv2.split(img)

cv2.imshow("Blue Channel", b)
cv2.imshow("Green Channel", g)
cv2.imshow("Red Channel", r)

cv2.imwrite("blue_channel.jpg", b)
cv2.imwrite("green_channel.jpg", g)
cv2.imwrite("red_channel.jpg", r)

zero = np.zeros_like(g)

merged = cv2.merge([b, zero, r])

cv2.imshow("merged Image", merged)

cv2.imwrite("merged_image.jpg", merged)

cv2.waitKey(0)

cv2.destroyAllWindows()