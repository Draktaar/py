import sys


def ispunctuation(char: str) -> bool:
    """ Return True if char is a punctuation character """
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    return char in punctuation


def main():
    """ Entry point: Read the string and stock each letter type """
    try:
        if len(sys.argv) > 2:
            print("AssertionError: more than one argument is provided")
            return 1
        if len(sys.argv) == 1:
            print("What is the text to count?")
            text = sys.stdin.read()
        else:
            text = sys.argv[1]
    except Exception:
        return 1

    total = 0
    upper = 0
    lower = 0
    punctuation = 0
    space = 0
    digit = 0

    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif ispunctuation(char):
            punctuation += 1
        elif char.isspace():
            space += 1
        elif char.isdigit():
            digit += 1
        total += 1

    print("The text contains", total, "characters:")
    print(upper, "upper letters")
    print(lower, "lower letters")
    print(punctuation, "punctuation marks")
    print(space, "spaces")
    print(digit, "digits")

    return 0


if __name__ == "__main__":
    sys.exit(main())
