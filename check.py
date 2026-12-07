import cv2
import os

file = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

print("File location:")
print(file)

print("Does file exist?")
print(os.path.exists(file))