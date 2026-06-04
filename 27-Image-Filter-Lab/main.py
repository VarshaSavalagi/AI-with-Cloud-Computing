import cv2
import matplotlib.pyplot as plt

print("\n===== IMAGE FILTER LAB =====\n")

# Load Image
image = cv2.imread("sample_Image.png")

if image is None:
    print("Error: sample_Image.png not found!")
    exit()

# Convert BGR to RGB for plotting
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Blur
blurred = cv2.GaussianBlur(image, (11, 11), 0)

# Edge Detection
edges = cv2.Canny(gray, 100, 200)

# Save outputs
cv2.imwrite("grayscale.png", gray)
cv2.imwrite("blurred.png", blurred)
cv2.imwrite("edges.png", edges)

# Create comparison image
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(rgb_image)
plt.title("Original")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(cv2.cvtColor(blurred, cv2.COLOR_BGR2RGB))
plt.title("Blurred")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(edges, cmap="gray")
plt.title("Edges")
plt.axis("off")

plt.tight_layout()
plt.savefig("comparison.png")
plt.close()

# Save report
with open("filter_report.txt", "w") as report:

    report.write("IMAGE FILTER LAB REPORT\n")
    report.write("=" * 40 + "\n\n")

    report.write("Filters Applied:\n")
    report.write("1. Grayscale Conversion\n")
    report.write("2. Gaussian Blur\n")
    report.write("3. Edge Detection (Canny)\n\n")

    report.write("Generated Files:\n")
    report.write("- grayscale.png\n")
    report.write("- blurred.png\n")
    report.write("- edges.png\n")
    report.write("- comparison.png\n")

print("Generated Successfully:")
print("✓ grayscale.png")
print("✓ blurred.png")
print("✓ edges.png")
print("✓ comparison.png")
print("✓ filter_report.txt")