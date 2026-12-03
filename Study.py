import sys

import pandas as pd

LOG_FILE = "student_log.csv"
REQUIRED_COLUMNS = ["date", "subject", "minutes"]
DATE_FORMAT = "%Y-%m-%d"


def check_row(row):
    """Return (date, subject, minutes) for a good row.

    Raises ValueError with a plain-English reason if the row is bad.
    """
    date = row["date"].strip()
    subject = row["subject"].strip()
    minutes = row["minutes"].strip()

    if not (date or subject or minutes):
        raise ValueError("empty line")
    if not date:
        raise ValueError("date is empty")
    if not subject:
        raise ValueError("subject is empty")
    if not minutes:
        raise ValueError("minutes is empty")

    try:
        date = pd.to_datetime(date, format=DATE_FORMAT).strftime(DATE_FORMAT)
    except ValueError:
        raise ValueError(f"invalid date '{date}' (use YYYY-MM-DD)") from None

    try:
        minutes = int(minutes)
    except ValueError:
        raise ValueError(f"minutes '{minutes}' is not a whole number") from None
    if minutes <= 0:
        raise ValueError(f"minutes must be more than 0, got {minutes}")

    return date, subject, minutes


def load_log(filename):
    """Read the CSV and split it into good rows and bad rows.

    Returns (clean_df, bad_rows), where bad_rows is a list of
    (line_number, reason, raw_text) tuples.
    """
    bad_rows = []

    def report_malformed_line(fields):
        # Called by pandas for lines with too many columns; None = skip it.
        bad_rows.append(("?", "wrong number of columns", ",".join(fields)))
        return None

    raw = pd.read_csv(
        filename,
        dtype=str,
        keep_default_na=False,   # keep empty cells as "" instead of NaN
        skip_blank_lines=False,  # so empty lines are reported, not hidden
        engine="python",
        on_bad_lines=report_malformed_line,
    ).fillna("")  # lines with too few columns come back as NaN; treat as empty
    raw.columns = raw.columns.str.strip().str.lower()

    missing = [col for col in REQUIRED_COLUMNS if col not in raw.columns]
    if missing:
        raise ValueError(f"missing column(s): {', '.join(missing)}")

    good_rows = []
    for index, row in raw.iterrows():
        line_number = index + 2  # +1 for the header, +1 because index starts at 0
        try:
            good_rows.append(check_row(row))
        except ValueError as error:
            raw_text = ",".join(row[REQUIRED_COLUMNS])
            bad_rows.append((line_number, str(error), raw_text))

    clean = pd.DataFrame(good_rows, columns=REQUIRED_COLUMNS)
    return clean, bad_rows


def print_report(clean, bad_rows):
    """Print the bad rows and the study summary."""
    if bad_rows:
        print("Bad rows skipped:")
        for line_number, reason, raw_text in bad_rows:
            print(f"  line {line_number}: {reason}  ->  {raw_text!r}")
        print()

    if clean.empty:
        print("No valid rows found, nothing to report.")
        return

    total_per_subject = (
        clean.groupby("subject")["minutes"].sum().sort_values(ascending=False)
    )
    total_per_day = clean.groupby("date")["minutes"].sum()

    best_day = total_per_day.idxmax()
    worst_day = total_per_day.idxmin()

    print("Total minutes per subject:")
    for subject, minutes in total_per_subject.items():
        print(f"  {subject}: {minutes}")

    print(f"\nAverage per day: {total_per_day.mean():.1f} minutes")
    print(f"Best day:  {best_day} ({total_per_day[best_day]} minutes)")
    print(f"Worst day: {worst_day} ({total_per_day[worst_day]} minutes)")
    print(f"Rows skipped: {len(bad_rows)}")


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else LOG_FILE

    try:
        clean, bad_rows = load_log(filename)
    except FileNotFoundError:
        sys.exit(f"Error: file '{filename}' not found. Put it in the same folder.")
    except pd.errors.EmptyDataError:
        sys.exit(f"Error: file '{filename}' is empty.")
    except ValueError as error:
        sys.exit(f"Error: {error}")

    print_report(clean, bad_rows)


if __name__ == "__main__":
    main()
