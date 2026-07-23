# Formats CCB giving data into pretty printed fields

## Requirements

- Python3
- pip3

- To install these dependencies

  ```bash
  brew install python3
  ```

## Init Environment

1. Create a virtual environment for pandas

   ```bash
   python3 -m venv deps
   source deps/bin/activate
   python3 -m pip install pandas
   ```

   - If "deps/" exists in your environment, only activate the venv

     ```bash
     source deps/bin/activate
     ```

2. Drop your giving csv into this directory and rename the `givings_file` variable in `config.py`

   ```python
   givings_file = "transaction_summary.csv"
   ```

- NOTE: do not check in sensitive files

1. Put the date range you want in `config.py` to split pledgers on this campaign, delete this function if you do not need this in `filters`.

2. From the "Pledge and Giving Summary" the "Unpledged Given (all-time)" and "Pledged Given(all-time)" can be filled into `config.py` for some data validation in `pledged` & `given`

## Run Formatter

```bash
python3 split.py
```
