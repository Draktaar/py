from typing import Any


def cal_mean(*args) -> float:
    """Return the mean value"""
    r = 0
    for x in args:
        r += x
    r /= len(args)
    return r


def cal_median(*args) -> float:
    """Return the median value"""
    lst = sorted(args)
    mid = int(len(lst) / 2)

    result = [lst[mid]]

    if len(lst) % 2 == 0:
        result.append(lst[mid - 1])

    return cal_mean(*result)


def cal_quartile(*args) -> list[float]:
    """Return a list quartile of Q1 and Q3"""
    lst = sorted(args)
    length = len(lst)
    q1 = float(lst[int(length * 0.25)])
    q3 = float(lst[int(length * 0.75)])
    return [q1, q3]


def cal_std(*args) -> float:
    """Return the standard deviation"""
    return cal_var(*args) ** 0.5


def cal_var(*args) -> float:
    """Return the variance"""
    r = cal_mean(*args)
    sqr_diff = [(x - r) ** 2 for x in args]
    return cal_mean(*sqr_diff)


ACTIONS = {"mean": cal_mean,
           "median": cal_median,
           "quartile": cal_quartile,
           "std": cal_std,
           "var": cal_var, }


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Takes any args, and dispatch kwargs, print directly the value"""
    for x in kwargs.values():
        try:
            val = ACTIONS[x](*args)
            print(f"{x}: {val}")
        except KeyError:
            pass
        except (ZeroDivisionError, IndexError):
            print("ERROR")
