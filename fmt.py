import pandas as pd
import csv

from config import givings_file, fmt_file, Column


def convert_to_dollar(df):
    df[Column.GIVEN] = df[Column.GIVEN].apply(lambda x: f"${float(x):,.2f}")
    return df


def clean_names(n, sep):
    names = str(n).split(sep)
    return names[0] + " and " + names[1] if len(names) > 1 else names[0]


def split_transaction_name(n):
    """Transaction summary names look like 'Last, First1 & First2'.

    Rebuild the raw comma/ampersand forms that clean_names already knows
    how to split, so the rest of the pipeline doesn't need to change:
      - first names: "First1, First2" (clean_names(n, ", "))
      - full name:   "First1 & First2 Last" (clean_names(n, " & "))
    """
    n = str(n)
    last, _, firsts = n.partition(", ")
    if not firsts:
        last, firsts = "", last
    first_names = firsts.replace(" & ", ", ")
    full_name = f"{firsts} {last}".strip()
    return first_names, full_name


def normalize_source(df):
    df = df.rename(columns={Column.SOURCE_GIVEN: Column.GIVEN})
    split = df[Column.SOURCE_NAME].apply(split_transaction_name)
    df[Column.NAME] = split.apply(lambda t: t[0])
    df[Column.REPLACED_NAME] = split.apply(lambda t: t[1])
    return df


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
        givings = normalize_source(givings)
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
