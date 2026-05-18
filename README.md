# CNN Vision Explorer

Understanding Convolutional Neural Networks from scratch using NumPy and PyTorch.

## Overview

This project explores the fundamental building blocks of Convolutional Neural Networks (CNNs) by implementing convolution operations manually and visualizing how kernels interact with images.

Instead of relying entirely on high-level deep learning APIs, this project focuses on understanding the internal mechanics behind:

- Convolution
- Kernels / Filters
- Padding
- Stride
- Feature Maps
- Output Shape Calculation

The goal is to build a strong foundation in computer vision and deep learning engineering.

---

## Features

- Manual 2D convolution implementation using NumPy
- Custom padding implementation
- Stride experimentation
- Output shape calculation
- Vertical edge detection
- Horizontal edge detection
- Feature map visualization
- Step-by-step convolution understanding

---

## Project Structure

```bash
cnn-vision-explorer/
│
├── data/
│
├── notebooks/
│   └── 01_convolution_manual.ipynb
│
├── src/
│   ├── convolution.py
│   └── visualize.py
│
├── results/
│   └── feature_maps/
│
├── README.md
├── requirements.txt
└── app.py
```

---

## Technologies Used

- Python
- NumPy
- Matplotlib
- OpenCV
- Jupyter Notebook

---

## Manual Convolution

The convolution operation is implemented manually without using deep learning frameworks.

Example:

```python
def convolution2d(image, kernel, stride=1, padding=0):
```

This implementation includes:

- Sliding window operation
- Element-wise multiplication
- Summation
- Padding support
- Stride support

---

## Output Shape Formula

The output size of convolution is calculated using:

[
\frac{W - F + 2P}{S} + 1
]

Where:

- `W` = Input size
- `F` = Kernel size
- `P` = Padding
- `S` = Stride

---

## Example Kernels

### Vertical Edge Detection

```python
vertical_kernel = np.array([
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1]
])
```

### Horizontal Edge Detection

```python
horizontal_kernel = np.array([
    [-1, -1, -1],
    [0, 0, 0],
    [1, 1, 1]
])
```

---

## Visualizations

The project visualizes:

- Original image
- Feature maps
- Edge detection results
- Convolution outputs

This helps understand how CNNs extract spatial patterns from images.

---

## Example Workflow

```text
Input Image
    ↓
Kernel / Filter
    ↓
Convolution Operation
    ↓
Feature Map
```

---

## Future Improvements

Planned next steps include:

- CNN implementation with PyTorch
- FashionMNIST classification
- Feature map visualization
- Learned filter visualization
- Grad-CAM explainability
- Transfer learning with ResNet
- Streamlit deployment

---

## Why This Project?

Many deep learning projects directly use high-level APIs such as:

```python
nn.Conv2d(...)
```

without fully understanding how convolution works internally.

This project focuses on understanding the mathematical and engineering foundations behind CNNs before moving into more advanced architectures.

---

## Learning Goals

This project was built to strengthen understanding of:

- Computer Vision
- Deep Learning Fundamentals
- CNN Internals
- Tensor Operations
- Feature Extraction
- AI Engineering Concepts

---

## Author

Abdul Aziz

Computer Vision & AI Engineering Enthusiast
