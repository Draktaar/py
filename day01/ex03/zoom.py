from load_image import ft_load
from matplotlib import pyplot as plt
import numpy as np


# def grayscale(r: int, g: int, b: int) -> int:
#     return 0.3 * r + 0.59 * g + 0.11 * b


def main():
    try:
        img = ft_load("animal.jpeg")
        print(img)
    except TypeError as e:
        print(f"Error : {e}")
        exit(1)

    row = 200
    col = 400
    crop_img = img[row:row + 400, col:col + 400]

    # gray_img = np.zeros((400, 400, 1), dtype=np.uint8)
    # for y in range(400):
    #     for x in range(400):
    #         r, g, b = crop_img[x, y]
    #         gray_img[x, y] = grayscale(r, g, b)

    gray_arr = np.array([[0.3], [0.59], [0.11]])
    gray_img = (crop_img @ gray_arr).astype(np.uint8)

    shape = gray_img.shape
    print("New shape afer slicing:", shape, "or", (shape[0], shape[1]))
    print(gray_img)
    plt.imshow(gray_img, cmap="gray")
    plt.show()


if __name__ == "__main__":
    main()
