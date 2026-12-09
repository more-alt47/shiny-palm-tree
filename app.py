"""Summarize integer-cent service charges locally without contacting cloud APIs."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--service", help="Only include charges for this service")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    if not isinstance(records, list) or not all(
        isinstance(row, dict) and isinstance(row.get("service"), str) and row["service"]
        and type(row.get("cents")) is int and row["cents"] >= 0 for row in records
    ):
        parser.error("expected records with a nonempty service and nonnegative integer cents")
    totals: dict[str, int] = {}
    for row in records:
        service = row["service"]
        if args.service is None or service == args.service:
            totals[service] = totals.get(service, 0) + row["cents"]
    print(json.dumps({"total_cents": sum(totals.values()), "by_service": dict(sorted(totals.items()))}, indent=2))


if __name__ == "__main__":
    main()
