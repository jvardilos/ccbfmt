import pandas as pd
import csv

from config import givings_file, fmt_file, Column


def convert_to_dollar(df):
    df[Column.GIVEN] = df[Column.GIVEN].apply(lambda x: f"${float(x):,.2f}")
    return df


def clean_names(n, sep):
    names = str(n).split(sep)
    return names[0] + " and " + names[1] if len(names) > 1 else names[0]


def fmt(g):
    g[Column.NAME] = g[Column.NAME].apply(lambda n: clean_names(n, ", "))
    g[Column.REPLACED_NAME] = g[Column.REPLACED_NAME].apply(lambda n: clean_names(n, " & "))
    g = g[g[Column.GIVEN] != 0]
    g = convert_to_dollar(g)

    return g


def create_csv(title, df):
    try:
        cols = [
            Column.NAME,
            Column.REPLACED_NAME,
            Column.GIVEN,
            Column.EMAIL,
        ]
        df[cols].to_csv(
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
        f = fmt(givings)
        create_csv(fmt_file, f)
    except FileNotFoundError:
        print("Error: {} not found.".format(givings_file))
    except pd.errors.EmptyDataError:
        print("Error: No data in the file.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
