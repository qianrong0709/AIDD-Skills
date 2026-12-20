#!/usr/bin/env python3
"""Inspect published PocketLens inference configurations. No network or model execution."""
import argparse
import json
import re
from pathlib import Path

ATLAS = Path(__file__).resolve().parents[1] / "references" / "atlas.json"


def run(args=None, atlas_path=ATLAS):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("methods", nargs="*", help="exact method names or configuration IDs")
    p.add_argument("--list", action="store_true", help="show compact catalog index")
    p.add_argument("--task", help="match exact catalog task")
    p.add_argument("--state", help="match explicit pocket state; omit to retain unknowns")
    p.add_argument("--search", help="case-insensitive substring search across record text")
    p.add_argument("--available", help="comma-separated catalog input labels")
    p.add_argument("--check-text", type=Path, help="check method-name mentions in a local manuscript")
    p.add_argument("--json", action="store_true", help="emit structured JSON")
    opt = p.parse_args(args)
    try:
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        manuscript = opt.check_text.read_text(encoding="utf-8") if opt.check_text else None
    except (OSError, ValueError) as err:
        p.error(str(err))
    records = atlas["records"]
    folded = lambda x: x.strip().casefold()
    ids = lambda rec: {folded(rec["name"]), folded(rec["id"])}
    labels = {folded(i) for row in records for i in (row.get("inputs") or [])}
    inventory = {folded(i) for i in opt.available.split(",") if i.strip()} if opt.available is not None else None
    if inventory is not None and inventory - labels:
        p.error("unknown input labels: " + ", ".join(sorted(inventory - labels)))
    wants = {folded(n) for n in opt.methods}

    def check(row):
        if wants and not (wants & ids(row)):
            return False
        for key in ("task", "state"):
            value = getattr(opt, key)
            if value and (not row.get(key) or folded(row[key]) != folded(value)):
                return False
        return not opt.search or folded(opt.search) in folded(json.dumps(row, ensure_ascii=False))

    selected = [row for row in records if check(row)]
    unmatched = [n for n in opt.methods if not any(folded(n) in ids(row) for row in records)]
    excluded = [row["id"] for row in records if wants & ids(row) and row not in selected]

    def present(row):
        out = {k: row.get(k) for k in ("id", "name", "variant", "task", "state")} if opt.list else dict(row)
        if inventory is not None:
            inputs = row.get("inputs")
            missing = None if not inputs else [i for i in inputs if folded(i) not in inventory]
            out["inventory"] = {"status": "unknown" if missing is None else "missing" if missing else "listed_inputs_available",
                                "missing": missing}
        if manuscript is not None:
            pattern = r"(?<![\w-])" + re.escape(row["name"]) + r"(?![\w-])"
            out["method_name_mentioned"] = bool(re.search(pattern, manuscript, re.IGNORECASE))
        return out

    output = {k: v for k, v in atlas.items() if k != "records"}
    output.update({"records": [present(row) for row in selected],
                   "unmatched_requests": unmatched, "filtered_configurations": excluded})
    if opt.json:
        print(json.dumps(output, indent=2, ensure_ascii=False))
    else:
        for item in output["records"]:
            line = " | ".join(str(item.get(k) or "unknown") for k in ("id", "name", "task", "state"))
            print(line)
            if not opt.list:
                print("  Inputs:", ", ".join(item.get("inputs") or []) or "unknown")
                print("  Paper:", item.get("paper") or "unknown")
            if "inventory" in item:
                info = item["inventory"]
                print("  Inventory:", info["status"], ", ".join(info["missing"] or []))
            if "method_name_mentioned" in item:
                print("  Exact name mentioned:", item["method_name_mentioned"])
        if not selected:
            print("No matching configurations.")
        if unmatched:
            print("Unmatched requests:", ", ".join(unmatched))
        if excluded:
            print("Filtered configurations:", ", ".join(excluded))
        print("Catalog source:", atlas["source"])
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
