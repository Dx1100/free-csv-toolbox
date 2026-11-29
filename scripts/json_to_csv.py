import argparse
import csv
import json
import sys
from pathlib import Path

def convert_json_to_csv(json_path: Path, output_path: Path):
    if not json_path.exists():
        print(f"Error: JSON file '{json_path}' not found.")
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as src:
        try:
            data = json.load(src)
        except json.JSONDecodeError as err:
            print(f"Invalid JSON format: {err}")
            sys.exit(1)

    if isinstance(data, dict):
        # If the top level has a list container, look for it
        for val in data.values():
            if isinstance(val, list) and val and isinstance(val[0], dict):
                data = val
                break
        else:
            data = [data]

    if not data or not isinstance(data, list):
        print("Could not find a list of records to flatten.")
        sys.exit(1)

    fieldnames = list({key for item in data if isinstance(item, dict) for key in item.keys()})
    
    with open(output_path, "w", newline="", encoding="utf-8") as dest:
        writer = csv.DictWriter(dest, fieldnames=fieldnames)
        writer.writeheader()
        for record in data:
            if isinstance(record, dict):
                writer.writerow({k: record.get(k, "") for k in fieldnames})

    print(f"Converted {len(data):,} records from '{json_path.name}' to '{output_path.name}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Flatten JSON arrays or API payloads into a CSV spreadsheet.")
    parser.add_argument("file", type=str, help="Path to input JSON file")
    parser.add_argument("--output", type=str, default="output.csv", help="Destination CSV file")
    args = parser.parse_args()
    convert_json_to_csv(Path(args.file), Path(args.output))
