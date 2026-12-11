from load_csv import load
import matplotlib.pyplot as plt
import pandas as pd
import sys


MULTI = {"k": 1000,
         "m": 1000000,
         "b": 1000000000}


def convert_number(nbr: str) -> float:
    if pd.isna(nbr):
        return float("nan")
    digits = nbr.lower().strip()
    if digits[-1] in MULTI:
        return round(float(digits[:-1]) * MULTI[digits[-1]])
    return round(float(digits))


def format_multi_labels(x, pos):
    for suffix in reversed(MULTI):
        if x / MULTI[suffix] >= 1:
            val = f"{x / MULTI[suffix]:.1f}".removesuffix(".0")
            return f"{val}{suffix.upper()}"
    return f"{x:.0f}"


def main():
    df = load("population_total.csv")
    if df is None:
        sys.exit(1)

    try:
        df = df.set_index("country")

        c1_name = "France"
        c2_name = "China"

        country1 = df.loc[c1_name, df.columns.astype("int32") <= 2050]
        country2 = df.loc[c2_name, df.columns.astype("int32") <= 2050]

        c1 = country1.map(convert_number)
        c2 = country2.map(convert_number)

    except KeyError as e:
        print(f"{type(e).__name__}: {e}")
        sys.exit(1)

    _, ax = plt.subplots()
    ax.plot(c1.index.astype("int32"), c1.values, label=c1_name)
    ax.plot(c2.index.astype("int32"), c2.values, label=c2_name)

    ax.yaxis.set_major_formatter(format_multi_labels)
    ax.legend()

    ax.set_xlabel("Year")
    ax.set_ylabel("Population")
    ax.set_title("Population Projections")

    plt.show()


if __name__ == "__main__":
    main()
