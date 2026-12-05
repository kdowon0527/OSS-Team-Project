"""Summarize a numeric CSV column using Python's standard library."""

import argparse
import csv
from decimal import Decimal, DecimalException


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 CSV file with a header")
    parser.add_argument("column", help="Name of the numeric column")
    args = parser.parse_args()

    try:
        with open(args.file, encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            if (reader.fieldnames or []).count(args.column) != 1:
                parser.error(f"expected one column named {args.column!r}")
            values = []
            for row in reader:
                cell = row[args.column]
                if cell is None or None in row:
                    parser.error(f"line {reader.line_num}: invalid column count")
                if not cell.strip():
                    continue
                try:
                    value = Decimal(cell.strip())
                except DecimalException:
                    parser.error(f"line {reader.line_num}: expected a number")
                if not value.is_finite():
                    parser.error(f"line {reader.line_num}: expected a finite number")
                values.append(value)
        if not values:
            parser.error("the selected column has no numbers")

        total = sum(values)
        average = total / len(values)
    except (OSError, UnicodeError, csv.Error, DecimalException) as error:
        parser.error(str(error))

    print(f"count: {len(values)}")
    print(f"sum: {total}")
    print(f"mean: {average}")
    print(f"min: {min(values)}")
    print(f"max: {max(values)}")


if __name__ == "__main__":
    main()
