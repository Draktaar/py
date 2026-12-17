def square(x: int | float) -> int | float:
    """Return the power of 2"""
    return x ** 2


def pow(x: int | float) -> int | float:
    """Return the power himself"""
    return x ** x


def outer(x: int | float, function) -> object:
    """Create a closure that call function each time the object is called"""
    count = x

    def inner() -> float:
        nonlocal count
        count = function(count)
        return count
    return inner
