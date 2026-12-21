#!/usr/bin/env python3
"""Inspect published PocketLens inference configurations. No network or model execution."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ATLAS = Path(__file__).resolve().parents[1] / "references" / "atlas.json"


def mentioned(name, text):
    # Chinese prose frequently places Han characters directly beside a Latin model name.
    word = re.escape(unicodedata.normalize("NFKC", name).casefold())
    return bool(re.search(r"(?<![a-z0-9_])" + word + r"(?![a-z0-9_])", text))


def comparison_checks(rows):
    if not rows:
        return []
    messages = []
    for field, label in (("task", "Design task"), ("inputs", "Listed inputs"),
                         ("state", "Input state"), ("adaptation", "Pocket treatment"),
                         ("size_rule", "Atom-count rule"), ("dataset", "Matched test split"),
                         ("evaluation", "Scoring protocol")):
        values = {tuple(sorted(v)) if isinstance(v, list) else v
                  for row in rows if (v := row.get(field))}
        missing = sum(not row.get(field) for row in rows)
        if len(values) > 1:
            if field == "task":
                messages.append("Separate tasks before selecting baselines.")
            else:
                messages.append(f"Different values across configurations for {label.lower()}.")
        if missing:
            messages.append(f"{label} unverified for {missing}/{len(rows)} configurations.")
    messages.append("Verify how pockets were located, how ligand size was chosen and which reference information was used.")
    messages.append("Check split, sampling budget, scoring mode and failure denominators before comparing scores.")
    return messages


def table(rows):
    def cell(value):
        if isinstance(value, list):
            value = ", ".join(value)
        return (value or "Unknown").replace("|", r"\|").replace("\n", " ")

    keys = ("task", "inputs", "state", "adaptation", "size_rule")
    header = ["Configuration", "Task", "Listed inputs", "Input state", "Pocket treatment", "Atom count"]
    if rows and "inventory" in rows[0]:
        header.append("Input check")
    if rows and "method_name_mentioned" in rows[0]:
        header.append("Name in text")
    print("| " + " | ".join(header + ["Sources"]) + " |")
    print("|" + "---|" * (len(header) + 1))
    for row in rows:
        values = [cell(row["id"])] + [cell(row.get(k)) for k in keys]
        if "inventory" in row:
            info = row["inventory"]
            values.append("Missing " + cell(info["missing"]) if info["missing"] else info["status"])
        if "method_name_mentioned" in row:
            values.append("Yes" if row["method_name_mentioned"] else "No")
        refs = []
        seen = set()
        for label, link in (("Paper", row.get("paper")), ("Inputs", row["evidence"]["inputs"]["source"]),
                            ("Size", row["evidence"].get("size_rule", {}).get("source"))):
            if link and link not in seen:
                seen.add(link)
                refs.append(f"[{label}]({link})")
        print("| " + " | ".join(values + [" · ".join(refs)]) + " |")
    print()


def run(args=None, atlas_path=ATLAS):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("methods", nargs="*", help="exact method names or configuration IDs")
    p.add_argument("--list", action="store_true", help="show compact catalog index")
    p.add_argument("--task", help="match exact catalog task")
    p.add_argument("--adaptation", "--treatment", help="exact pocket treatment label or Unknown")
    p.add_argument("--state", help="match explicit pocket state; omit to retain unknowns")
    p.add_argument("--search", help="case-insensitive substring search across record text")
    p.add_argument("--available", help="comma-separated catalog input labels")
    p.add_argument("--check-text", type=Path, help="check method-name mentions in a local manuscript")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--markdown", action="store_true", help="source-linked comparison table")
    mode.add_argument("--json", action="store_true", help="emit structured JSON")
    opt = p.parse_args(args)
    if opt.list and opt.markdown:
        p.error("Use --list or --markdown separately")
    try:
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        manuscript = opt.check_text.read_text(encoding="utf-8") if opt.check_text else None
    except (OSError, ValueError) as err:
        p.error(str(err))
    if manuscript is not None:
        manuscript = unicodedata.normalize("NFKC", manuscript).casefold()
    records = atlas["records"]
    if not records or len({r["id"] for r in records}) != len(records):
        p.error("Empty catalog or duplicate configuration IDs")

    folded = lambda x: unicodedata.normalize("NFKC", x).strip().casefold()
    ids = lambda rec: {folded(rec["name"]), folded(rec["id"])}
    labels = {folded(i) for row in records for i in (row.get("inputs") or [])}
    atlas["input_labels"] = sorted({i for row in records for i in (row.get("inputs") or [])})
    inventory = {folded(i) for i in opt.available.split(",") if i.strip()} if opt.available is not None else None
    if inventory is not None and inventory - labels:
        p.error("unknown input labels: " + ", ".join(sorted(inventory - labels)) +
                ". Available labels: " + ", ".join(atlas["input_labels"]))
    wants = {folded(n) for n in opt.methods}

    def check(row):
        if wants and not (wants & ids(row)):
            return False
        for key in ("task", "state", "adaptation"):
            value = getattr(opt, key)
            if value and folded(row.get(key) or "unknown") != folded(value):
                return False
        fields = ("id", "name", "variant", "task", "inputs", "representation", "adaptation", "framework",
                  "state", "outputs", "dataset", "evaluation", "notes", "size_rule")
        return not opt.search or any(folded(opt.search) in folded(str(row.get(k) or "")) for k in fields)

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
            out["method_name_mentioned"] = mentioned(row["name"], manuscript)
        return out

    output = {k: v for k, v in atlas.items() if k != "records"}
    output.update({"records": [present(row) for row in selected],
                   "unmatched_requests": unmatched, "filtered_configurations": excluded,
                   "checks": comparison_checks(selected)})
    if opt.json:
        print(json.dumps(output, indent=2, ensure_ascii=False))
    else:
        if opt.list:
            print("Input labels:", ", ".join(atlas["input_labels"]))
        if opt.markdown and selected:
            table(output["records"])
        for item in ([] if opt.markdown else output["records"]):
            line = " | ".join(str(item.get(k) or "unknown") for k in ("id", "name", "task", "state"))
            print(line)
            if not opt.list:
                print("  Inputs:", ", ".join(item.get("inputs") or []) or "unknown")
                print("  Pocket:", item.get("adaptation") or "unknown")
                print("  Atom count:", item.get("size_rule") or "unknown")
                print("  Paper:", item.get("paper") or "unknown")
            if "inventory" in item:
                info = item["inventory"]
                print("  Inventory:", info["status"], ", ".join(info["missing"] or []))
            if "method_name_mentioned" in item:
                print("  Exact name mentioned:", item["method_name_mentioned"])
        if not opt.list:
            for message in output["checks"]:
                print("- " + message)
            print()
        if not selected:
            print("No matching configurations.")
        if unmatched:
            print("Unmatched requests:", ", ".join(unmatched))
        if excluded:
            print("Filtered configurations:", ", ".join(excluded))
        if opt.markdown:
            print(f"[PocketLens atlas]({atlas['source']}) · {atlas['curation_date']}"
                  f" · Supplement checked {atlas['supplement_checked']}")
        else:
            print("Catalog source:", atlas["source"])
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
