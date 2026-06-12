import cv2
import mediapipe as mp
import numpy as np

# Webcam start
cap = cv2.VideoCapture(0)

# Mediapipe Hands
mpHands = mp.solutions.hands

hands = mpHands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Drawing utility
mpDraw = mp.solutions.drawing_utils

# Canvas
canvas = np.zeros((480, 640, 3), dtype=np.uint8)

# Previous points
px = 0
py = 0

while True:

    # Read frame
    success, frame = cap.read()

    if not success:
        break

    # Flip frame
    frame = cv2.flip(frame, 1)

    # Resize
    frame = cv2.resize(frame, (640, 480))

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hands
    result = hands.process(rgb)

    # If hand detected
    if result.multi_hand_landmarks:

        for handLms in result.multi_hand_landmarks:

            # Draw hand landmarks
            mpDraw.draw_landmarks(
                frame,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            # Index finger tip
            tip = handLms.landmark[8]

            h, w, c = frame.shape

            x = int(tip.x * w)
            y = int(tip.y * h)

            # Draw circle
            cv2.circle(frame, (x, y), 10, (0, 0, 255), -1)

            # Prevent random line
            if px == 0 and py == 0:
                px = x
                py = y

            # Draw line
            cv2.line(canvas, (px, py), (x, y), (255, 0, 0), 5)

            # Update points
            px = x
            py = y

    else:
        px = 0
        py = 0

    # Combine frame + drawing
    output = cv2.add(frame, canvas)

    # Show output
    cv2.imshow("Virtual Drawing Board", output)

    key = cv2.waitKey(1)

    # Save image
    if key == ord('s'):
        cv2.imwrite("drawing.png", output)
        print("Drawing Saved")

    # Quit
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()