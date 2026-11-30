import sys


def ishigher(n):
    """Return lambda boolean check for higher then n"""
    return lambda x: len(x) > n


def main():
    """Entry point: check the argurment to be an int then
       print every word higher than integer N"""
    try:
        assert len(sys.argv) == 3

        S = sys.argv[1]
        N = sys.argv[2]

        assert N.isdecimal()
        N = int(N)

    except AssertionError:
        print("AssertionError: the arguments are bad")
        return 1

    words = S.split()
    higher = ishigher(N)
    print([x for x in words if higher(x)])
    return 0


if __name__ == "__main__":
    main()
