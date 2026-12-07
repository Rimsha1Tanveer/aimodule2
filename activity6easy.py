import cv2

# Load face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Open the webcam
camera = cv2.VideoCapture(0)

while True:

    # Get a picture from the camera
    success, frame = camera.read()

    if not success:
        break

    # Change the picture to black and white
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Find faces
    faces = face_detector.detectMultiScale(gray)

    # Draw a box around every face
    for x, y, width, height in faces:
        cv2.rectangle(
            frame,
            (x, y),
            (x + width, y + height),
            (255, 0, 0),
            2
        )

    # Show the camera
    cv2.imshow("Face Detector", frame)

    # Press Q to stop
    if cv2.waitKey(1) == ord("q"):
        break

# Close the camera
camera.release()
cv2.destroyAllWindows()