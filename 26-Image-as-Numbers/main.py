import cv2
import numpy as np

print("\n===== IMAGE AS NUMBERS =====\n")

# Load image
image = cv2.imread("sample_image.jpg")

# Check image loaded
if image is None:
    print("Error: sample_image.jpg not found!")
    exit()

# Image shape
height, width, channels = image.shape

print("Image Shape:")
print(image.shape)

print("\nHeight:", height)
print("Width :", width)
print("Channels:", channels)

# Total pixels
total_pixels = height * width

print("\nTotal Pixels:", total_pixels)

# First pixel value
print("\nPixel Value at (0,0):")
print(image[0, 0])

# Center pixel
center_x = height // 2
center_y = width // 2

print("\nCenter Pixel Value:")
print(image[center_x, center_y])

print("\n===== CHANNEL EXPLANATION =====")
print("OpenCV stores images in BGR format:")
print("B = Blue")
print("G = Green")
print("R = Red")

print("\nSample Pixel Interpretation:")
pixel = image[0, 0]

print(f"Blue : {pixel[0]}")
print(f"Green: {pixel[1]}")
print(f"Red  : {pixel[2]}")

print("\nImage successfully analyzed.")