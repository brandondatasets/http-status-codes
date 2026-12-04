#!/usr/bin/env python3
"""Export data/http-status-codes.csv to JSON, typeahead.js, DAT, and TXT formats."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "http-status-codes.csv"
JSON_PATH = ROOT / "data" / "http-status-codes.json"
BY_CODE_JSON_PATH = ROOT / "data" / "http-status-codes-by-code.json"
TYPEAHEAD_PATH = ROOT / "data" / "http-status-codes-typeahead.json"
DAT_PATH = ROOT / "data" / "http-status-codes.dat"
TXT_PATH = ROOT / "data" / "http-status-titles.txt"


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    json_rows = []
    by_code = {}
    typeahead_rows = []

    for row in rows:
        code_int = int(row["code"])
        item = {
            "code": code_int,
            "title": row["title"],
            "category": row["category"],
            "description": row["description"],
            "rfc": row["rfc"],
        }
        json_rows.append(item)
        by_code[row["code"]] = {
            "title": row["title"],
            "category": row["category"],
            "description": row["description"],
            "rfc": row["rfc"],
        }

        tokens = list(dict.fromkeys([row["code"], row["category"]] + row["title"].split()))
        typeahead_rows.append({
            "value": f"{code_int} {row['title']}",
            "code": code_int,
            "title": row["title"],
            "category": row["category"],
            "description": row["description"],
            "rfc": row["rfc"],
            "tokens": tokens,
        })

    JSON_PATH.write_text(json.dumps(json_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    BY_CODE_JSON_PATH.write_text(json.dumps(by_code, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    TYPEAHEAD_PATH.write_text(json.dumps(typeahead_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    with DAT_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="|", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    TXT_PATH.write_text("\n".join(f"{row['code']} {row['title']}" for row in rows) + "\n", encoding="utf-8")
    print(f"Exported {len(rows)} HTTP status codes to JSON, lookup JSON, typeahead JSON, DAT, and TXT.")


if __name__ == "__main__":
    main()
