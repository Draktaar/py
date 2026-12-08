from PIL import Image
import numpy as np
import os


def ft_load(path: str) -> np.ndarray:

    ext = os.path.splitext(path)[1]
    if ext not in (".jpg", ".jpeg"):
        raise TypeError("not a supported extension")

    img = Image.open(path)
    arr = np.asarray(img)

    return arr
