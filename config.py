givings_file = "transaction_summary.csv"
fmt_file = "formatted.csv"


class Column:
    GIVEN = "Total"
    REPLACED_NAME = "Full Name(s)"
    NAME = "First Name(s)"
    EMAIL = "Email"

    # transaction_summary.csv ships these as a single combined "Name" column
    # (formatted "Last, First1 & First2") and "Amount" instead of "Total".
    SOURCE_NAME = "Name"
    SOURCE_GIVEN = "Amount"
