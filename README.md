# Free CSV Toolbox: CLI Automation & In-Browser Utilities

A curated toolkit of lightweight Python scripts for processing multi-gigabyte tabular datasets without excessive RAM consumption.

For users seeking an instant, zero-installation graphic interface that executes entirely within local browser memory, visit **[Free CSV Toolbox](https://freecsvtoolbox.com/)**.

---

## ⚡ Online Web Application (Zero Server Uploads)

If you prefer not to configure Python runtimes or run terminal commands, the web suite provides 100% client-side data transformations powered by Web Workers:

- 🔪 **[Split Large CSV Files](https://freecsvtoolbox.com/split-csv/)** – Partition multi-million row exports by row counts, target sizes, or column categories.
- 🔗 **[Merge CSV Files](https://freecsvtoolbox.com/merge-csv/)** – Stack multiple monthly spreadsheets while automatically stripping duplicate headers.
- 👁️ **[Large CSV Viewer](https://freecsvtoolbox.com/csv-viewer/)** – Inspect and search 500MB+ files with virtualized windowing under 55MB RAM.
- 🔄 **[JSON to CSV Converter](https://freecsvtoolbox.com/json-to-csv/)** – Flatten nested REST API responses and document databases into tabular sheets.
- 📊 **[CSV to JSON Converter](https://freecsvtoolbox.com/csv-to-json/)** – Transform spreadsheet tables into structured JSON arrays.
- 📑 **[Bank Statement PDF to CSV](https://freecsvtoolbox.com/pdf-to-csv/)** – Extract transaction ledgers directly in local device RAM.
- 🔄 **[TSV to CSV Converter](https://freecsvtoolbox.com/tsv-to-csv/)** – Swap tab delimiters to standard RFC 4180 commas without quotation collisions.

---

## 🛠️ Python Automation Scripts

This repository includes standalone command-line scripts located in `scripts/`:

### 1. `split_csv.py`
Divides large CSV files into manageable segments using low-memory streaming iterators:
```bash
python scripts/split_csv.py input.csv --rows 200000
```

### 2. `merge_csv.py`
Combines multiple CSV files in a directory while retaining a single header row and standardizing line endings:
```bash
python scripts/merge_csv.py --dir ./exports --output combined.csv
```

### 3. `json_to_csv.py`
Flattens structured JSON records into tabular columns:
```bash
python scripts/json_to_csv.py input.json --output flattened.csv
```

---

## 🔒 Security & Privacy Notice
All tools available at [freecsvtoolbox.com](https://freecsvtoolbox.com/) operate entirely client-side. No files are uploaded to remote servers or third-party storage.

## License
Distributed under the MIT License.
