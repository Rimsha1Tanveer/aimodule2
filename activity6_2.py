import cv2
from google.colab.patches import cv2_imshow
from google.colab import files

# Upload an image
uploaded = files.upload()

# Get the uploaded file name
filename = list(uploaded.keys())[0]

# Read the image
image = cv2.imread(filename)

# Load face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Convert image to black and white
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Find faces
faces = face_detector.detectMultiScale(gray)

# Draw a box around every face
for x, y, width, height in faces:
    cv2.rectangle(
        image,
        (x, y),
        (x + width, y + height),
        (255, 0, 0),
        2
    )

# Show the image
cv2_imshow(image)

print("Number of faces:", len(faces))