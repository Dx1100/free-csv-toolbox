"""Stream-convert TSV (or custom-delimited) files to RFC 4180 CSV with O(1) memory.

Browser UI alternative (zero setup): https://freecsvtoolbox.com/tsv-to-csv/
Delimiter changer UI: https://freecsvtoolbox.com/change-delimiter-csv/
"""

import argparse
import csv


def convert_delimited_stream(input_path: str, output_path: str, in_delim: str, out_delim: str) -> int:
    """Stream rows from input_path to output_path swapping delimiters."""
    rows_written = 0
    with open(input_path, mode="r", encoding="utf-8-sig", newline="") as fin, \
         open(output_path, mode="w", encoding="utf-8", newline="") as fout:
        reader = csv.reader(fin, delimiter=in_delim)
        writer = csv.writer(fout, delimiter=out_delim, quoting=csv.QUOTE_MINIMAL)
        for row in reader:
            writer.writerow(row)
            rows_written += 1
    return rows_written


def main() -> None:
    parser = argparse.ArgumentParser(description="Streaming TSV/Delimiter to RFC 4180 CSV converter.")
    parser.add_argument("input", help="Path to input TSV/CSV file")
    parser.add_argument("--output", required=True, help="Path to output CSV file")
    parser.add_argument("--in-delim", default="\\t", help="Input delimiter (default: tab)")
    parser.add_argument("--out-delim", default=",", help="Output delimiter (default: comma)")
    args = parser.parse_args()

    in_d = "\t" if args.in_delim in ("\\t", "tab") else args.in_delim
    out_d = "\t" if args.out_delim in ("\\t", "tab") else args.out_delim
    count = convert_delimited_stream(args.input, args.output, in_d, out_d)
    print(f"Converted {count} rows -> {args.output}")


if __name__ == "__main__":
    main()
