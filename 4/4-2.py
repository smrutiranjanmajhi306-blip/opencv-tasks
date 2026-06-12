import cv2

cap = cv2.VideoCapture(0)

while True:

    # Read frame
    success, frame = cap.read()
    h, w, c = frame.shape

    small = cv2.resize(frame, (w//2, h//2))

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Gray Image", gray)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()