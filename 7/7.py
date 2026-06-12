import cv2
import mediapipe as mp
import math

cap = cv2.VideoCapture(0)

mpHands = mp.solutions.hands

hands = mpHands.Hands()

mpDraw = mp.solutions.drawing_utils

led_on = False

while True:

    success, frame = cap.read()

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    if result.multi_hand_landmarks:

        for handLms in result.multi_hand_landmarks:

            mpDraw.draw_landmarks(
                frame,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            h, w, c = frame.shape

            thumb = handLms.landmark[4]

            index = handLms.landmark[8]

            x1 = int(thumb.x * w)
            y1 = int(thumb.y * h)

            x2 = int(index.x * w)
            y2 = int(index.y * h)

            cv2.circle(frame, (x1, y1), 10, (255, 0, 0), -1)
            cv2.circle(frame, (x2, y2), 10, (0, 255, 0), -1)

            distance = math.hypot(x2 - x1, y2 - y1)

            if distance < 30:

                led_on = not led_on

                cv2.waitKey(300)

    color = (0, 0, 255)

    if led_on:
        color = (0, 255, 0)

    cv2.circle(frame, (100, 100), 40, color, -1)

    cv2.imshow("LED Indicator", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()