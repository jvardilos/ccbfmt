import pandas as pd
import csv

from config import givings_file, fmt_file, Column


def convert_to_dollar(df):
    df[Column.Given] = df[Column.Given].apply(lambda x: f"${float(x):,.2f}")
    return df


def remove_zeros(df):
    return df[df[Column.Given] != 0]


def breakdowns(g):
    g = g[g[Column.Given] != 0]
    g = convert_to_dollar(g)

    return g


def create_csv(title, df):
    try:
        df.to_csv(
            title,
            encoding="utf-8-sig",
            index=False,
            quoting=csv.QUOTE_ALL,
            quotechar='"',
        )
    except Exception as e:
        print(f"Failed to create CSV: {e}")


def main():
    try:
        givings = pd.read_csv(givings_file, encoding="utf-8-sig")
        # families = pd.read_csv(families_file, encoding="utf-8-sig")
        fmt = breakdowns(givings)
        create_csv(fmt_file, fmt)
    except FileNotFoundError:
        print("Error: {} or {} not found.".format(givings_file))
    except pd.errors.EmptyDataError:
        print("Error: No data in the file.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
