import cv2
import time

# Start webcam
cap = cv2.VideoCapture(0)

# Previous time
prev_time = 0

while True:

    # Read frame
    success, frame = cap.read()

    if not success:
        break

    # Current time
    current_time = time.time()

    # Calculate FPS
    fps = 1 / (current_time - prev_time)

    prev_time = current_time

    # Convert FPS into integer
    fps = int(fps)

    # Display FPS on screen
    cv2.putText(frame,
                "FPS: " + str(fps),
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    # Show webcam feed
    cv2.imshow("Webcam Feed", frame)

    key = cv2.waitKey(1)

    # Save image when 's' is pressed
    if key == ord('s'):

        filename = "image.jpg"

        cv2.imwrite(filename, frame)

        print("Image Saved")

    # Quit when 'q' is pressed
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()