import cv2
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread("americans hi.PNG")

# Change image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Show the original image
plt.imshow(gray, cmap="gray")
plt.title("Original Image")
plt.axis("off")
plt.show()

while True:

    print("\nChoose an option:")
    print("1. Sobel Edge Detection")
    print("2. Canny Edge Detection")
    print("3. Laplacian Edge Detection")
    print("4. Gaussian Blur")
    print("5. Median Filter")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Sobel
    if choice == "1":
        sobel = cv2.Sobel(gray, cv2.CV_64F, 1, 1, ksize=3)

        plt.imshow(abs(sobel), cmap="gray")
        plt.title("Sobel Edges")
        plt.axis("off")
        plt.show()

    # Canny
    elif choice == "2":
        edges = cv2.Canny(gray, 100, 200)

        plt.imshow(edges, cmap="gray")
        plt.title("Canny Edges")
        plt.axis("off")
        plt.show()

    # Laplacian
    elif choice == "3":
        edges = cv2.Laplacian(gray, cv2.CV_64F)

        plt.imshow(abs(edges), cmap="gray")
        plt.title("Laplacian Edges")
        plt.axis("off")
        plt.show()

    # Gaussian Blur
    elif choice == "4":
        blur = cv2.GaussianBlur(image, (5, 5), 0)

        plt.imshow(cv2.cvtColor(blur, cv2.COLOR_BGR2RGB))
        plt.title("Gaussian Blur")
        plt.axis("off")
        plt.show()

    # Median Filter
    elif choice == "5":
        blur = cv2.medianBlur(image, 5)

        plt.imshow(cv2.cvtColor(blur, cv2.COLOR_BGR2RGB))
        plt.title("Median Filter")
        plt.axis("off")
        plt.show()

    # Exit
    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Please enter a number from 1 to 6.")