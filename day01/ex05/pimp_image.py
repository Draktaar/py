from matplotlib import pyplot as plt
import numpy as np


def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image."""
    invert_arr = 255 - array
    plt.imshow(invert_arr)
    plt.show()
    return invert_arr


def ft_red(array) -> np.ndarray:
    """Show only the red channel of the image."""
    red_arr = np.copy(array)
    red_arr[..., [1, 2]] = array[..., [1, 2]] * 0
    plt.imshow(red_arr)
    plt.show()
    return red_arr


def ft_green(array) -> np.ndarray:
    """Show only the green channel of the image."""
    green_arr = np.copy(array)
    green_arr[..., [0, 2]] = array[..., [0, 2]] - array[..., [0, 2]]
    plt.imshow(green_arr)
    plt.show()
    return green_arr


def ft_blue(array) -> np.ndarray:
    """Show only the blue channel of the image."""
    blue_arr = np.copy(array)
    blue_arr[..., [0, 1]] = 0
    plt.imshow(blue_arr)
    plt.show()
    return blue_arr


def ft_grey(array) -> np.ndarray:
    """Grayscale all rgb channel of the image."""
    gray_arr = np.copy(array)
    gray_arr[..., 0] = gray_arr[..., 2] = gray_arr[..., 1]
    plt.imshow(gray_arr)
    plt.show()
    return gray_arr
