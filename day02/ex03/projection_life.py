from load_csv import load
import matplotlib.pyplot as plt
import matplotlib.ticker as tck
import sys


MULTI = {"k": 1000,
         "m": 1000000,
         "b": 1000000000}


def format_multi_label(x, pos):
    for i in reversed(MULTI):
        if x / MULTI[i] >= 1:
            return f"{x / MULTI[i]:.0f}{i.upper()}"
    return f"{x:.0f}"


def main():
    df_life = load("life_expectancy_years.csv")
    df_incm = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")

    year = "1900"

    try:
        df_l = df_life.set_index("country")
        df_i = df_incm.set_index("country")
        life = df_l.loc[:, year]
        incm = df_i[year]
    except Exception:
        sys.exit(1)

    _, ax = plt.subplots()
    ax.plot(incm.values, life.values, 'o')

    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(format_multi_label)

    ax.set_xlabel("Gross domestic product")
    ax.set_ylabel("Life Expectancy")
    ax.set_title(year)

    plt.show()

if __name__ == "__main__":
    main()