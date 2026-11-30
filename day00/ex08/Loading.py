import os

MARGIN = 7


def str_pourcent(cur: int, total: int) -> str:
    """Return the pourcent as a string"""
    return (str(int(cur / total * 100)) + "%").rjust(4)


def str_progress(cur: int, total: int) -> str:
    """Return progress bar as a string"""
    len_pourcent = len(str_pourcent(cur, total))
    len_total = len(str_total(cur, total))
    size = os.get_terminal_size().columns - len_pourcent - len_total - MARGIN
    filled = int(cur / total * size)

    bar = "["
    bar += "=" * filled
    bar += ">"
    bar += " " * (size - filled)
    bar += "]"
    return bar


def str_total(cur: int, total: int) -> str:
    """Return current / total as a string"""
    return str(cur) + "/" + str(total)


def str_result(cur: int, total: int) -> str:
    """Return the whole result as a string"""
    return (
        str_pourcent(cur, total) + "|" +
        str_progress(cur, total) + "| " +
        str_total(cur, total)
    )


def ft_tqdm(lst: range) -> None:
    """Traverse the range and print the actual progress"""
    print(str_result(0, len(lst)), end='\r')
    i = 0
    for x in lst:
        i += 1
        yield x
        print(str_result(i, len(lst)), end='\r')
    print(str_result(i, len(lst)), end='\r')
