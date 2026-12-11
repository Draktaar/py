from load_csv import load
import matplotlib.pyplot as plt
import sys


def main():
    df = load("life_expectancy_years.csv")
    if df is None:
        sys.exit(1)

    try:
        df = df.set_index("country")
        france = df.loc["France"]
    except KeyError as e:
        print(f"{type(e).__name__}:{e}")
        sys.exit(1)

    _, ax = plt.subplots()
    ax.plot(france.index.astype("int32"), france.values)
    ax.set_xlabel("Year")
    ax.set_ylabel("Life expectancy")
    ax.set_title("France Life expectancy Projections")

    plt.show()


if __name__ == "__main__":
    main()
