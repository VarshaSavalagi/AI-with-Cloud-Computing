# Image as Numbers

## Assignment Details

**Assignment Name:** Image as Numbers  

---

## Objective

To understand how digital images are represented as numerical arrays and analyze image properties such as dimensions, channels, and pixel values.

---

## Technologies Used

- Python 3
- OpenCV
- NumPy

---

## Project Description

Computers do not see images the way humans do.

Every image is stored as a matrix of numbers where each pixel contains color intensity values.

This project loads an image and analyzes:

- Image dimensions
- Number of channels
- Pixel values
- Color representation

---

## Features

- Load image using OpenCV
- Display image shape
- Calculate total pixels
- Extract pixel values
- Analyze RGB/BGR channels

---

## Sample Output

```text
Image Shape:
(720, 1280, 3)

Height: 720
Width : 1280
Channels: 3
```

---

## Understanding Image Shape

```text
(height, width, channels)
```

Example:

```text
(720, 1280, 3)
```

Where:

- 720 → Height
- 1280 → Width
- 3 → Color Channels

---

## Channel Information

OpenCV stores color images in:

```text
BGR Format
```

- Blue
- Green
- Red

---

## Tasks Performed

1. Loaded an image.
2. Displayed image shape.
3. Calculated image dimensions.
4. Extracted pixel values.
5. Explained color channels.

---

## Learning Outcome

Through this assignment, I learned:

- Digital image representation
- Pixel structure
- Image dimensions
- Color channels
- Basics of Computer Vision

---

## Real-World Applications

- Face Recognition
- Object Detection
- Medical Imaging
- Self-Driving Cars
- Image Classification

---

## Project Structure

```text
26-Image-as-Numbers
│
├── main.py
├── README.md
├── sample_image.jpg
```
---

## Program Output

![alt text](<Screenshot 2026-06-04 134446.png>)

---

## Conclusion

Images are fundamentally matrices of numerical values. Understanding image dimensions, channels, and pixel data is the first step toward learning Computer Vision and Deep Learning.