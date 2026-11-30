import sys

MORSE = {
    " ": "/ ",
    "A": ".- ",
    "B": "-... ",
    "C": "-.-. ",
    "D": "-.. ",
    "E": ". ",
    "F": "..-. ",
    "G": "--. ",
    "H": ".... ",
    "I": ".. ",
    "J": ".--- ",
    "K": "-.- ",
    "L": ".-.. ",
    "M": "-- ",
    "N": "-. ",
    "O": "--- ",
    "P": ".--. ",
    "Q": "--.- ",
    "R": ".-. ",
    "S": "... ",
    "T": "- ",
    "U": "..- ",
    "V": "...- ",
    "W": ".-- ",
    "X": "-..- ",
    "Y": "-.-- ",
    "Z": "--.. ",
    "0": "----- ",
    "1": ".---- ",
    "2": "..--- ",
    "3": "...-- ",
    "4": "....- ",
    "5": "..... ",
    "6": "-.... ",
    "7": "--... ",
    "8": "---.. ",
    "9": "----. ",
}


def isspacealphanum(string) -> bool:
    """ Return True if every char of string is authorized """
    authorized_char = (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "abcdefghijklmnopqrstuvwxyz"
        "0123456789 "
    )
    if not string:
        return False
    for c in string:
        if c not in authorized_char:
            return False
    return True


def main():
    """Entry point: upper the argument and check it is
    alphanumeric + space and encode it into morse"""
    try:
        assert len(sys.argv) == 2
        assert isspacealphanum(sys.argv[1])
        decoded = sys.argv[1].upper()

    except AssertionError:
        print("AssertionError: the arguments are bad")
        return 1

    encoded = "".join([MORSE[c] for c in decoded])
    print(encoded.strip())

    return 0


if __name__ == "__main__":
    sys.exit(main())
