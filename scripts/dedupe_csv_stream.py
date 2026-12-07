"""Remove duplicate rows from large CSV files while preserving header and row order.

Browser UI alternative (zero setup): https://freecsvtoolbox.com/remove-duplicates-csv/
"""

import argparse
import csv
import hashlib


def dedupe_csv(input_path: str, output_path: str, key_column: str | None = None) -> tuple[int, int]:
    """Deduplicate CSV rows by full row or key_column, keeping first occurrence."""
    seen: set[str] = set()
    kept = 0
    removed = 0

    with open(input_path, mode="r", encoding="utf-8-sig", newline="") as fin, \
         open(output_path, mode="w", encoding="utf-8", newline="") as fout:
        reader = csv.reader(fin)
        writer = csv.writer(fout, quoting=csv.QUOTE_MINIMAL)

        header = next(reader, None)
        if header is None:
            return 0, 0
        writer.writerow(header)

        key_idx = None
        if key_column:
            if key_column not in header:
                raise ValueError(f"Column '{key_column}' not found in header: {header}")
            key_idx = header.index(key_column)

        for row in reader:
            raw_key = row[key_idx] if key_idx is not None and key_idx < len(row) else "|".join(row)
            digest = hashlib.blake2b(raw_key.encode("utf-8"), digest_size=16).hexdigest()
            if digest in seen:
                removed += 1
                continue
            seen.add(digest)
            writer.writerow(row)
            kept += 1

    return kept, removed


def main() -> None:
    parser = argparse.ArgumentParser(description="Deduplicate CSV rows by full row or specific column.")
    parser.add_argument("input", help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to deduplicated output CSV")
    parser.add_argument("--key-column", default=None, help="Optional column name to deduplicate on")
    args = parser.parse_args()

    kept, removed = dedupe_csv(args.input, args.output, args.key_column)
    print(f"Kept {kept} unique rows, removed {removed} duplicates -> {args.output}")


if __name__ == "__main__":
    main()
