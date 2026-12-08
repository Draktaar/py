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
    gray_img = crop_img @ grayscale

    print("New shape afer slicing:", gray_img.shape, "or (400, 400)")
    print(gray_img)

    # transpose


if __name__ == "__main__":
    main()
