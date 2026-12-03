# Study Time Tracker

A small Python tool that shows where my study time actually goes. I log my study sessions in a CSV file, and the program reads it and prints real numbers: which subject gets the most time and which days are lost.

## What it does

`study.py` reads `student_log.csv` and prints:

- Total minutes per subject
- Average minutes per day
- Best day (most minutes) and worst day (fewest minutes)
- Number of rows skipped
- Every bad row, with its line number and the reason it was skipped

## Files

| File | Purpose |
|---|---|
| `study.py` | The program (uses pandas) |
| `student_log.csv` | My 7-day study log |
| `README.md` | This file |

## Requirements

- Python 3
- pandas

Install pandas with:

```
pip install pandas
```

## How to run

1. Put `study.py` and `student_log.csv` in the same folder.
2. Open a terminal in that folder.
3. Run:

```
python Study.py
```

To use a different file:

```
python study.py other_log.csv
```

## Log file format

The CSV file needs three columns: `date`, `subject`, `minutes`.

```
date,subject,minutes
2026-11-25,Maths,60
2026-11-25,Physics,45
2026-11-26,English,40
```

- Write dates as `YYYY-MM-DD`.
- Minutes must be a whole number greater than 0.

## How bad rows are handled

Real data has mistakes, so the program checks every row before using it. A row is skipped if:

- the date is empty or not in `YYYY-MM-DD` format
- the subject is empty
- the minutes are empty, not a whole number, or less than 1
- the line is blank or has the wrong number of columns

The check uses `try/except`. A bad row never crashes the program. It prints the line number and the reason, counts the row as skipped, and carries on with the rest.

The program also shows a clear message if the file is missing, empty, or has the wrong column names.

## Example output

```
Bad rows skipped:
  line 7: minutes 'abc' is not a whole number  ->  '2026-11-27,Physics,abc'
  line 8: subject is empty  ->  '2026-11-27,,30'

Total minutes per subject:
  Maths: 90
  Physics: 75
  Chemistry: 60
  English: 40

Average per day: 66.2 minutes
Best day:  2026-11-25 (105 minutes)
Worst day: 2026-11-29 (30 minutes)
Rows skipped: 2
```

*(This is example output on test data, not my real results.)*

## How the code is organised

- `check_row()` checks one row and raises a `ValueError` with the reason if it is bad.
- `load_log()` reads the CSV with pandas and splits the rows into good and bad.
- `print_report()` calculates and prints the results.
- `main()` runs everything and handles file errors.

## AI use

I used an AI assistant to help me with solving Errors. AI also help  me some edgecases such like during implimentation of groupby or some advance Concept in pandas. I tested the program myself.
