#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Translate one invented, already allocated purchase line into a staging ledger."""

import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
MATCH = ("reporting_entity", "organizational_boundary", "activity_boundary",
         "period_start", "period_end", "gwp_basis")
PROVENANCE = ("record_id", "supplier_evidence", "purchase_reference", "allocation",
              "estimate_method")


def required(record, key):
    value = record.get(key) if isinstance(record, dict) else None
    if not isinstance(value, str) or value.strip().casefold() in (
        "", "unknown", "unspecified", "not provided", "n/a", "tbd"
    ):
        raise ValueError(f"Missing {key}")
    return value


def quantity(record, key):
    try:
        value = Decimal(required(record, key))
    except InvalidOperation as error:
        raise ValueError(f"Invalid {key}") from error
    if not value.is_finite() or value < 0:
        raise ValueError(f"Invalid {key}")
    return value


def tonnes(kg):
    # Shift the decimal point exactly, including for inputs with many digits.
    sign, digits, exponent = kg.as_tuple()
    raw = format(Decimal((sign, digits, exponent - 3)), "f")
    return raw.rstrip("0").rstrip(".") if "." in raw else raw


def stage(source, destination):
    for key in MATCH:
        if required(source, key) != required(destination, key):
            raise ValueError(f"Mismatched {key}")
    for record in (source, destination):
        if required(record, "category") != "1":
            raise ValueError("Only category 1 is supported")
        if required(record, "emissions_basis") != "gross":
            raise ValueError("A gross amount is required")
    if required(source, "aggregation") != "allocated_purchase_line":
        raise ValueError("Source must be one allocated purchase line")
    if required(destination, "aggregation") != "category_contribution":
        raise ValueError("One purchase line can only be staged as a category contribution")
    if (required(source, "unit"), required(destination, "unit")) != ("kgCO2e", "tCO2e"):
        raise ValueError("Supported unit change is kgCO2e to tCO2e")

    amount = quantity(source, "amount")
    uncertainty = source.get("uncertainty", {})
    lower, upper = quantity(uncertainty, "lower"), quantity(uncertainty, "upper")
    if not lower <= amount <= upper:
        raise ValueError("Source estimate lies outside the given sensitivity range")
    interpretation = required(uncertainty, "interpretation")
    lineage = source.get("lineage", {})
    for key in PROVENANCE:
        required(lineage, key)
    return {
        "status": "staged_contribution",
        "ledger_row": {
            **destination, "amount": tonnes(amount),
            "uncertainty": {"lower": tonnes(lower), "upper": tonnes(upper),
                            "interpretation": interpretation},
            "lineage": {**lineage, "source_amount": str(amount),
                        "source_unit": source["unit"], "operation": "kgCO2e / 1000 = tCO2e"}
        }
    }


def evaluate(source, destination):
    try:
        return stage(source, destination)
    except ValueError as error:
        return {"status": "blocked", "reason": str(error)}


def check(source, destination, output):
    if output != json.loads((HERE / "output.json").read_text()):
        raise SystemExit("Checked-in output differs from the result for this input.")
    ledger = output["ledger_row"]
    uncertainty = ledger["uncertainty"]
    amounts = (ledger["amount"], uncertainty["lower"], uncertainty["upper"])
    if amounts != ("12.5", "10", "15") or ledger["unit"] != "tCO2e":
        raise SystemExit("Expected 12.5 tCO2e with a sensitivity range of 10–15 tCO2e.")
    if uncertainty["interpretation"] != source["uncertainty"]["interpretation"]:
        raise SystemExit("Uncertainty interpretation changed.")
    if any(ledger["lineage"][key] != source["lineage"][key] for key in PROVENANCE):
        raise SystemExit("Source lineage changed.")
    trials = [
        ("source", "organizational_boundary", None, "Missing organizational_boundary"),
        ("destination", "activity_boundary", "Unspecified stages", "Mismatched activity_boundary"),
        ("destination", "reporting_entity", "Briar Metals", "Mismatched reporting_entity"),
        ("destination", "period_end", "2026-06-30", "Mismatched period_end"),
        ("destination", "gwp_basis", "A different GWP basis", "Mismatched gwp_basis"),
        ("source", "emissions_basis", "net", "A gross amount is required"),
        ("destination", "aggregation", "category_total", "as a category contribution"),
        ("destination", "aggregation", "entity_scope3_total", "as a category contribution"),
    ]
    for side, key, value, reason in trials:
        records = {"source": source.copy(), "destination": destination.copy()}
        if value is None:
            records[side].pop(key)
        else:
            records[side][key] = value
        result = evaluate(**records)
        if result["status"] != "blocked" or reason not in result["reason"]:
            raise SystemExit(f"Unexpected result for {side}.{key}: {result}")
        print(f"BLOCKED  {side}.{key} = {value!r}  |  {result['reason']}")
    print("PASS     Baseline matches output.json. All eight incompatible requests stopped.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=HERE / "input.json")
    parser.add_argument("--check", action="store_true", help="Verify the supplied baseline and stops")
    args = parser.parse_args()
    request = json.loads(args.input.read_text())
    source, destination = request["source"], request["destination"]
    result = evaluate(source, destination)
    if args.check:
        check(source, destination, result)
    else:
        print(json.dumps(result, indent=2))
        if result["status"] == "blocked":
            raise SystemExit(1)


if __name__ == "__main__":
    main()
