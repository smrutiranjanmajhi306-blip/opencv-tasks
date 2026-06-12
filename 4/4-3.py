import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    frame = cv2.resize(frame, (640, 480))

    small = cv2.resize(frame, (320, 240))

    top_left = small

    top_right = cv2.flip(small, 0)

    bottom_left = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)

    b, g, r = cv2.split(small)

    zero = np.zeros_like(b)

    red = cv2.merge([zero, zero, r])

    top = np.hstack((top_left, top_right))

    bottom = np.hstack((bottom_left, red))

    final = np.vstack((top, bottom))

    cv2.imshow("Output", final)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()