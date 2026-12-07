import cv2

# Load the image
image = cv2.imread("americans hi.PNG")

while True:

    print("\nChoose a filter:")
    print("r - Red")
    print("b - Blue")
    print("g - Green")
    print("i - More Red")
    print("d - Less Blue")
    print("q - Quit")

    key = input("Enter your choice: ")

    # Make a copy of the original image
    new_image = image.copy()

    # Red filter
    if key == "r":
        new_image[:, :, 0] = 0
        new_image[:, :, 1] = 0

    # Blue filter
    elif key == "b":
        new_image[:, :, 1] = 0
        new_image[:, :, 2] = 0

    # Green filter
    elif key == "g":
        new_image[:, :, 0] = 0
        new_image[:, :, 2] = 0

    # Increase red
    elif key == "i":
        new_image[:, :, 2] = cv2.add(new_image[:, :, 2], 50)

    # Decrease blue
    elif key == "d":
        new_image[:, :, 0] = cv2.subtract(new_image[:, :, 0], 50)

    # Quit
    elif key == "q":
        break

    else:
        print("Wrong choice!")
        continue

    # Show the image
    cv2.imshow("Color Filter", new_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()