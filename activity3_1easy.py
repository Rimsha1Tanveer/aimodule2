import cv2
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread("americans hi.PNG")

# Change BGR to RGB
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Draw a rectangle
cv2.rectangle(image, (20, 20), (170, 170), (255, 255, 0), 3)

# Draw another rectangle
cv2.rectangle(image, (300, 250), (500, 400), (255, 0, 255), 3)

# Draw circles
cv2.circle(image, (95, 95), 15, (0, 255, 0), -1)
cv2.circle(image, (400, 325), 15, (0, 255, 0), -1)

# Draw a line between the circles
cv2.line(image, (95, 95), (400, 325), (0, 255, 0), 3)

# Show the image
plt.imshow(image)
plt.axis("off")
plt.show()