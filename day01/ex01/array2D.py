import numpy as np


def slice_me(family: list, start: int, end: int) -> list:

    try:
        if not isinstance(family, list):
            raise TypeError("arg family not a list")

        fam_array = np.array(family)
        new_array = fam_array[start:end]

        if start < fam_array.shape[0] and fam_array.shape[1] < end:
            raise TypeError("start and/or end out of bound")

    except TypeError as e:
        print(f"Error: {e}")
        return None

    print("My shape is :", fam_array.shape)
    print("My new shape is :", new_array.shape)
    return new_array.tolist()
