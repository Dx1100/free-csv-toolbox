"""Extract repeating XML records (child tags + attributes) into a clean CSV table.

Browser UI alternative (zero setup):
- XML to CSV: https://freecsvtoolbox.com/xml-to-csv/
- CSV to XML: https://freecsvtoolbox.com/csv-to-xml/
"""

import argparse
import csv
import xml.etree.ElementTree as ET


def xml_to_csv(input_path: str, output_path: str, record_tag: str) -> int:
    """Parse repeating record_tag elements into tabular CSV rows."""
    tree = ET.parse(input_path)
    root = tree.getroot()
    records = root.findall(f".//{record_tag}")
    if not records:
        raise ValueError(f"No <{record_tag}> elements found in {input_path}")

    fieldnames: list[str] = []
    rows: list[dict[str, str]] = []

    for rec in records:
        row: dict[str, str] = {}
        for attr_k, attr_v in rec.attrib.items():
            col = f"@{attr_k}"
            row[col] = attr_v
            if col not in fieldnames:
                fieldnames.append(col)
        for child in rec:
            col = child.tag.split("}")[-1]
            row[col] = (child.text or "").strip()
            if col not in fieldnames:
                fieldnames.append(col)
        rows.append(row)

    with open(output_path, mode="w", encoding="utf-8", newline="") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert repeating XML records into clean CSV.")
    parser.add_argument("input", help="Path to input XML file")
    parser.add_argument("--tag", required=True, help="Repeating XML record element name (e.g. row, item, order)")
    parser.add_argument("--output", required=True, help="Path to output CSV file")
    args = parser.parse_args()

    count = xml_to_csv(args.input, args.output, args.tag)
    print(f"Extracted {count} <{args.tag}> records -> {args.output}")


if __name__ == "__main__":
    main()
