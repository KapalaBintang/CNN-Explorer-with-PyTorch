import numpy as np


def addPadding(image, pad):
    if pad == 0:
        return image

    return np.pad(image, ((pad, pad), (pad, pad)), 'constant', constant_values=0)


def outputSize(input_size, kernel_size, stride, padding):
    return int(((input_size - kernel_size + 2 * padding) / stride) + 1)


def convolution2d(image, kernel, padding=0, stride=1):
    image = addPadding(image, padding)

    image_height, image_width = image.shape
    kernel_height, kernel_width = kernel.shape

    output_height = outputSize(image_height, kernel_height, stride, 0)
    output_width = outputSize(image_width, kernel_width, stride, 0)

    output = np.zeros((output_height, output_width))

    for y in range(output_height):
        for x in range(output_width):

            y_start = y * stride
            y_end = y_start + kernel_height

            x_start = x * stride
            x_end = x_start + kernel_width

            region = image[y_start:y_end, x_start:x_end]

            output[y, x] = np.sum(region * kernel)

    return output
