import argparse
import csv
from pathlib import Path

def merge_csv_files(input_dir: Path, output_file: Path):
    csv_files = sorted(list(input_dir.glob("*.csv")))
    if not csv_files:
        print(f"No CSV files found in '{input_dir}'.")
        return

    print(f"Found {len(csv_files)} CSV file(s) to merge...")
    header_written = False
    total_rows = 0

    with open(output_file, "w", newline="", encoding="utf-8") as dest:
        writer = csv.writer(dest)
        for idx, file_path in enumerate(csv_files, 1):
            with open(file_path, "r", encoding="utf-8", errors="replace") as src:
                reader = csv.reader(src)
                try:
                    current_header = next(reader)
                except StopIteration:
                    continue

                if not header_written:
                    writer.writerow(current_header)
                    header_written = True

                file_rows = 0
                for row in reader:
                    writer.writerow(row)
                    file_rows += 1
                    total_rows += 1

                print(f"  [{idx}/{len(csv_files)}] Merged '{file_path.name}' ({file_rows:,} rows)")

    print(f"\nSuccessfully created '{output_file}' with {total_rows:,} total records.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Merge multiple CSV files while discarding duplicate headers.")
    parser.add_argument("--dir", type=str, default=".", help="Directory containing CSV files (default: current directory)")
    parser.add_argument("--output", type=str, default="merged_output.csv", help="Destination merged CSV filename")
    args = parser.parse_args()
    merge_csv_files(Path(args.dir), Path(args.output))
