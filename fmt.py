import pandas as pd
import csv

from config import givings_file, families_file, fmt_file, Column


def convert_to_dollar(df):
    df[Column.GIVEN] = df[Column.GIVEN].apply(lambda x: f"${float(x):,.2f}")
    return df


def remove_zeros(df):
    return df[df[Column.GIVEN] != 0]


def clean_names(n):
    names = str(n).split(" & ")
    return names[0] + " and " + names[1] if len(names) > 1 else names[0]


def get_contacts(givings, families):
    # replace/new column of names of primary/spouse by family id found in families list

    givings[Column.TEMP] = givings.groupby(Column.FAMILY_ID).cumcount()
    families[Column.TEMP] = families.groupby(Column.FAMILY_ID).cumcount()

    contacts = givings.merge(
        families[[Column.FAMILY_ID, Column.REPLACED_NAME, Column.TEMP]],
        on=[Column.FAMILY_ID, Column.TEMP],
        how="left",
    ).drop(columns=[Column.TEMP])

    return contacts


def fmt(g, f):

    g = get_contacts(g, f)

    g[Column.REPLACED_NAME] = g[Column.REPLACED_NAME].apply(clean_names)
    g = g[g[Column.GIVEN] != 0]
    g = convert_to_dollar(g)

    return g


def create_csv(title, df):
    try:
        cols = [
            Column.FAMILY_ID,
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
        families = pd.read_csv(families_file, encoding="utf-8-sig")
        f = fmt(givings, families)
        create_csv(fmt_file, f)
    except FileNotFoundError:
        print("Error: {} or {} not found.".format(givings_file, families_file))
    except pd.errors.EmptyDataError:
        print("Error: No data in the file.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
