from PIL import Image
import numpy as np
import os


def ft_load(path: str) -> np.ndarray:

    try:
        ext = os.path.splitext(path)[1]
        if not ext == ".jpg" or ext == ".jpeg":
            raise TypeError("not a supported extension")
    except TypeError as e:
        print(f"Error : {e}")
        return None

    img = Image.open(path)
    arr = np.asarray(img)

    print("The shape of image is :", arr.shape)
    return arr
