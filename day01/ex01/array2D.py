import numpy as np

def slice_me(family: list, start: int, end: int) -> list:
    #check
    fam_array = np.array(family)

    print("My shape is :", fam_array.shape)