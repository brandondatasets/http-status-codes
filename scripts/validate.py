#!/usr/bin/env python3
"""Validate the HTTP status codes dataset."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "data" / "http-status-codes.csv"
REQUIRED_FIELDS = ["code", "title", "category", "description", "rfc"]
CATEGORY_BY_HUNDRED = {
    1: "Informational",
    2: "Successful",
    3: "Redirection",
    4: "Client Error",
    5: "Server Error",
}
RFC_RE = re.compile(r"^RFC [0-9]+$")


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)


def main() -> None:
    if not DATASET.exists():
        fail(f"Missing dataset: {DATASET}")

    seen_codes: dict[int, int] = {}
    errors: list[str] = []

    with DATASET.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REQUIRED_FIELDS:
            fail(f"Expected header {REQUIRED_FIELDS}, found {reader.fieldnames}")

        for row_num, row in enumerate(reader, start=2):
            raw_code = row["code"].strip()
            title = row["title"].strip()
            category = row["category"].strip()
            description = row["description"].strip()
            rfc = row["rfc"].strip()

            try:
                code = int(raw_code)
            except ValueError:
                errors.append(f"row {row_num}: code must be an integer, got {raw_code!r}")
                continue

            if not 100 <= code <= 599:
                errors.append(f"row {row_num}: code {code} out of range 100-599")

            expected_category = CATEGORY_BY_HUNDRED.get(code // 100)
            if category != expected_category:
                errors.append(f"row {row_num}: expected category {expected_category!r} for {code}, got {category!r}")

            if not title:
                errors.append(f"row {row_num}: missing title")
            if title != row["title"]:
                errors.append(f"row {row_num}: title has leading or trailing whitespace")

            if not description:
                errors.append(f"row {row_num}: missing description")
            if description != row["description"]:
                errors.append(f"row {row_num}: description has leading or trailing whitespace")

            if not RFC_RE.fullmatch(rfc):
                errors.append(f"row {row_num}: invalid rfc {rfc!r}")

            seen_codes[code] = seen_codes.get(code, 0) + 1

    duplicates = sorted(code for code, count in seen_codes.items() if count > 1)
    if duplicates:
        errors.append(f"duplicate status codes found: {', '.join(map(str, duplicates))}")

    if errors:
        for error in errors[:100]:
            print(f"ERROR: {error}")
        sys.exit(1)

    print(f"Validated {len(seen_codes)} HTTP status code records.")


if __name__ == "__main__":
    main()
