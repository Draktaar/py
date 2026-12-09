from load_image import ft_load
from matplotlib import pyplot as plt
import numpy as np


def main():
    try:
        img = ft_load("animal.jpeg")
    except TypeError as e:
        print(f"Error : {e}")
        exit(1)

    row, col = 200, 400
    grayscale = np.array([[0.3], [0.59], [0.11]])

    crop_img = img[row:row + 400, col:col + 400]
    g_arr = (crop_img @ grayscale).astype(np.uint8)

    g_shape = g_arr.shape
    print("The shape of image is:", g_shape, "or", (g_shape[0], g_shape[1]))
    print(g_arr)

    r_arr = np.zeros((g_shape[1], g_shape[0]), dtype=np.uint8)
    for y in range(g_shape[1]):
        for x in range(g_shape[0]):
            r_arr[y, x] = g_arr[x, y]

    r_shape = r_arr.shape
    print("New shape after Transpose:", r_shape)
    print(r_arr)

    plt.imshow(r_arr, cmap="gray")
    plt.show()


if __name__ == "__main__":
    main()
