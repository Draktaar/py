import numpy as np


def give_bmi(h: list[int | float], w: list[int | float]) -> list[int | float]:
    """Takes two list of height and weight and calculate a list of bmi"""
    h_array = np.array(h)
    w_array = np.array(w)

    try:
        if isinstance():
            assert AssertionError
        if h_array.shape != w_array.shape:
            assert AssertionError
    except AssertionError:
        print("LengthError: lists not the same length")

    bmi_array = (w_array / (h_array * h_array))
    return bmi_array.tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Check and create a list of boolean if they are undert the limit"""
    bool_array = []
    for x in bmi:
        if x < limit:
            bool_array.append(False)
        else:
            bool_array.append(True)
    return bool_array
