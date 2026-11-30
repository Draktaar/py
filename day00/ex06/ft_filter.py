def ft_filter(function, iterator) -> list:
    """\
Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function is None:
        return [x for x in iterator if x]
    return [x for x in iterator if function(x)]
