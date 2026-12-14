"""Compare fictional item listings; never claim proof of ownership."""
import argparse
import csv
import json
import sys
from pathlib import Path


def compare(expected, observed, *, exact_case=False):
    if not expected or not observed or not expected.strip() or not observed.strip():
        return "not_observed"
    left, right = expected.strip(), observed.strip()
    if not exact_case:
        left, right = left.casefold(), right.casefold()
    return "consistent" if left == right else "conflicting"


def assess(inventory, listing):
    checks = {
        "model": compare(inventory.get("model"), listing.get("model")),
        "unit_serial": compare(inventory.get("unit_serial"), listing.get("unit_serial"),
                               exact_case=True),
        "unit_mark": compare(inventory.get("unit_mark"), listing.get("unit_mark")),
        "box_mark": compare(inventory.get("box_mark"), listing.get("box_mark")),
    }
    if "conflicting" in (checks["unit_serial"], checks["model"]):
        result = "conflict_to_resolve"
    elif checks["unit_serial"] == "consistent" and checks["model"] == "consistent":
        result = "strong_lead_needs_verification"
    else:
        result = "insufficient_unit_evidence"
    return {
        "listing": listing["id"],
        "reference_source": inventory["source"],
        "listing_source": listing["source"],
        **checks,
        "assessment": result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=Path("fixtures.json"))
    args = parser.parse_args()
    try:
        fixture = json.loads(args.input.read_text(encoding="utf-8-sig"))
        if fixture.get("simulation") is not True:
            raise ValueError("This practice tool only accepts a labeled fictional dataset.")
        matrix = [assess(fixture["inventory"], item) for item in fixture["listings"]]
        if not matrix:
            raise ValueError("No mock listings provided.")
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(matrix[0]), lineterminator=chr(10))
    writer.writeheader()
    writer.writerows(matrix)


if __name__ == "__main__":
    main()
