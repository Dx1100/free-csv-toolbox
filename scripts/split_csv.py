import argparse
import csv
import sys
from pathlib import Path

def split_file(file_path: Path, max_rows: int):
    if not file_path.exists():
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)

    print(f"Streaming '{file_path.name}' into chunks of {max_rows:,} rows...")
    with open(file_path, "r", encoding="utf-8", errors="replace") as source:
        reader = csv.reader(source)
        try:
            header = next(reader)
        except StopIteration:
            print("File is empty.")
            return

        part = 1
        buffer = []
        for row in reader:
            buffer.append(row)
            if len(buffer) >= max_rows:
                write_chunk(file_path.stem, part, header, buffer)
                part += 1
                buffer.clear()

        if buffer:
            write_chunk(file_path.stem, part, header, buffer)

    print(f"Done! Created {part} segment(s).")

def write_chunk(base_stem: str, part_num: int, header: list, rows: list):
    out_name = f"{base_stem}_part_{part_num:03d}.csv"
    with open(out_name, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"  -> Wrote {len(rows):,} rows to {out_name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Split a large CSV into parts without loading the whole file into RAM.")
    parser.add_argument("file", type=str, help="Path to input CSV file")
    parser.add_argument("--rows", type=int, default=200000, help="Maximum rows per output file (default: 200,000)")
    args = parser.parse_args()
    split_file(Path(args.file), args.rows)
