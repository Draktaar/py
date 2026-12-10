from load_image import ft_load
from matplotlib import pyplot as plt
import numpy as np
import sys


def main():
    try:
        img = ft_load("animal.jpeg")
    except TypeError as e:
        print(f"Error : {e}")
        sys.exit(1)

    row, col = 200, 400
    grayscale = np.array([0.3, 0.59, 0.11])

    crop_arr = img[row:row + 400, col:col + 400]
    gray_arr = (crop_arr @ grayscale).astype(np.uint8)

    gray_shp = gray_arr.shape
    print("The shape of image is:", gray_shp)
    print(gray_arr)

    rota_arr = np.zeros((gray_shp[1], gray_shp[0]), dtype=np.uint8)
    for y in range(gray_shp[1]):
        for x in range(gray_shp[0]):
            rota_arr[y, x] = gray_arr[x, y]

    rota_shp = rota_arr.shape
    print("New shape after Transpose:", rota_shp)
    print(rota_arr)

    plt.imshow(rota_arr, cmap="gray")
    plt.show()


if __name__ == "__main__":
    main()
