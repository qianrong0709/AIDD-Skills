#!/usr/bin/env python3
"""Inspect published PocketLens inference configurations. No network or model execution."""
import argparse
import json
import re
import unicodedata
from pathlib import Path
from collections import Counter

ATLAS = Path(__file__).resolve().parents[1] / "references" / "atlas.json"


def mentioned(name, text):
    # Chinese prose frequently places Han characters directly beside a Latin model name.
    # These names are common English words in prose about molecular models.
    sensitive = name in {"BInD", "FLAG", "DeCoDe", "PILOT"}
    word = re.escape(unicodedata.normalize("NFKC", name))
    return bool(re.search(r"(?<![A-Za-z0-9_])" + word + r"(?![A-Za-z0-9_])",
                          text, flags=0 if sensitive else re.IGNORECASE))


def comparison_checks(rows):
    if not rows:
        return []
    messages = []
    for field, label in (("task", "Design task"), ("inputs", "Listed inputs"),
                         ("state", "Input state"), ("adaptation", "Pocket treatment"),
                         ("size_rule", "Atom-count rule"), ("dataset", "Matched test split"),
                         ("evaluation", "Docking or affinity scoring protocol")):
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
    if any(row["input_scope"] == "paper" for row in rows):
        messages.append("Paper conditions may omit preprocessing and runtime inputs. A match is partial.")
    messages.append("Verify how pockets were located, how ligand size was chosen and which reference information was used.")
    messages.append("Check split, sampling budget, scoring mode and failure denominators before comparing scores.")
    return messages


def table(rows, atlas):
    def cell(value):
        if isinstance(value, list):
            value = ", ".join(value)
        return (value or "Unknown").replace("|", r"\|").replace("\n", " ")

    keys = ("task", "inputs", "state", "adaptation", "size_rule")
    header = ["Configuration", "Task", "Listed inputs", "Input state", "Pocket treatment", "Atom count"]
    header.append("Input evidence")
    if rows and "inventory" in rows[0]:
        header.append("Input check")
    if rows and "method_name_mentioned" in rows[0]:
        header.append("Name in text")
    print("| " + " | ".join(header + ["Sources"]) + " |")
    print("|" + "---|" * (len(header) + 1))
    for row in rows:
        link = f"{atlas['website']}#/methods/{row['method_id']}?config={row['id']}"
        values = [f"[{cell(row['id'])}]({link})"] + [cell(row.get(k)) for k in keys]
        values.append(atlas["input_scopes"][row["input_scope"]])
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


def evidence_gaps(audit):
    required = {"entry": "code_reviewed", "weights": "file_listed",
                "split": "code_reviewed", "protocol": "code_reviewed"}
    return [k for k, status in required.items() if audit[k]["status"] != status]


def report_audits(rows, atlas, markdown=False):
    for row in rows:
        audit = row["audit"]
        name = f"{row['name']} · {row['variant']}"
        print(f"### {name}" if markdown else name)
        print()
        missing = [atlas["audit_fields"][k] for k in row["audit_gaps"]]
        print("Evidence gaps · " + (", ".join(missing) or "None under the four criteria"))
        print()
        for key, label in atlas["audit_fields"].items():
            field = audit[key]
            status = atlas["audit_levels"][field["status"]]
            lead = f"**{label}**" if markdown else label
            print(f"{lead} ({status}) · {field['detail']}")
            print()
            for ref in field["sources"]:
                url, loc = ref["source"], ref["locator"]
                print(f"- [{loc}]({url})" if markdown else f"  {loc} · {url}")
            print()
    if rows:
        print("File listings establish visibility only. No checkpoint was loaded or model reproduced.")
        print()


def run(args=None, atlas_path=ATLAS):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("methods", nargs="*", help="exact method names or configuration IDs")
    p.add_argument("--gap", choices=["any", "entry", "weights", "split", "protocol"],
                   help="find audited configurations lacking inspected code or a matching weight listing")
    p.add_argument("--audit", action="store_true", help="show only configurations with four-part reproducibility notes")
    p.add_argument("--entry", choices=("code_reviewed", "on_request", "unverified"),
                   help="inference entry evidence within the audited configurations")
    p.add_argument("--split", choices=("code_reviewed", "reported", "partial", "unverified"),
                   help="dataset split evidence within the audited configurations")
    p.add_argument("--protocol", choices=("code_reviewed", "reported", "partial", "unverified"),
                   help="evaluation evidence within the audited configurations")
    p.add_argument("--weights", choices=("file_listed", "documented", "partial", "unverified"),
                   help="weight evidence within the audited configurations")
    p.add_argument("--summary", action="store_true", help="count distinct methods and configurations after filtering")
    p.add_argument("--family", choices=("geometry", "semantic", "reformulation", "adaptability"))
    p.add_argument("--table", type=int, choices=(1, 4), help="review table membership by method")
    p.add_argument("--representation", help="substring in a representation label")
    p.add_argument("--input-scope", choices=("entrypoint", "paper", "atlas"))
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
    if opt.summary and (opt.list or opt.markdown or opt.available is not None or opt.check_text):
        p.error("Use --summary with filters or --json only")
    try:
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        manuscript = opt.check_text.read_text(encoding="utf-8") if opt.check_text else None
    except (OSError, ValueError) as err:
        p.error(str(err))
    if manuscript is not None:
        manuscript = unicodedata.normalize("NFKC", manuscript)
    records = atlas["records"]
    if not records or len({r["id"] for r in records}) != len(records):
        p.error("Empty catalog or duplicate configuration IDs")

    folded = lambda x: unicodedata.normalize("NFKC", x).strip().casefold()
    methods = {m["id"]: m for m in atlas["methods"]}

    def ids(rec):
        aliases = methods[rec["method_id"]]["aliases"]
        return {folded(n) for n in [rec["name"], rec["id"], rec["method_id"], *aliases]}

    labels = {folded(i) for row in records for i in (row.get("inputs") or [])}
    atlas["input_labels"] = sorted({i for row in records for i in (row.get("inputs") or [])})
    inventory = {folded(i) for i in opt.available.split(",") if i.strip()} if opt.available is not None else None
    if inventory is not None and inventory - labels:
        p.error("unknown input labels: " + ", ".join(sorted(inventory - labels)) +
                ". Available labels: " + ", ".join(atlas["input_labels"]))
    wants = {folded(n) for n in opt.methods}

    exact_search = opt.search and any(folded(opt.search) in ids(row) for row in records)

    audit_filters = {k: getattr(opt, k) for k in atlas["audit_fields"] if getattr(opt, k)}
    show_audit = opt.audit or bool(audit_filters) or bool(opt.gap)

    def check(row):
        if wants and not (wants & ids(row)):
            return False
        audit = row.get("audit")
        if show_audit and not audit:
            return False
        if opt.gap:
            gaps = evidence_gaps(audit)
            if not gaps or (opt.gap != "any" and opt.gap not in gaps):
                return False
        if any(audit[k]["status"] != v for k, v in audit_filters.items()):
            return False
        method = methods[row["method_id"]]
        if opt.table and opt.table not in (method["review"] or {}).get("tables", []):
            return False
        if opt.representation and not any(folded(opt.representation) in folded(label) for label in row["representation"]):
            return False
        for key in ("task", "state", "adaptation", "family", "input_scope"):
            value = getattr(opt, key)
            if value and folded(row.get(key) or "unknown") != folded(value):
                return False
        fields = ("id", "name", "variant", "task", "inputs", "representation", "adaptation", "framework",
                  "state", "outputs", "dataset", "evaluation", "notes", "size_rule")
        if exact_search:
            return folded(opt.search) in ids(row)
        terms = [method["title"], method["summary"], *method["aliases"], *(row.get(k) for k in fields)]
        if audit:
            terms.extend(audit[k]["detail"] for k in atlas["audit_fields"])
        return not opt.search or any(folded(opt.search) in folded(str(v or "")) for v in terms)

    selected = [row for row in records if check(row)]
    unmatched = [n for n in opt.methods if not any(folded(n) in ids(row) for row in records)]
    excluded = [row["id"] for row in records if wants & ids(row) and row not in selected]

    def present(row):
        out = {k: row.get(k) for k in ("id", "method_id", "name", "variant", "task", "state", "family", "input_scope")} if opt.list else dict(row)
        if "audit" in row:
            out["audit_gaps"] = evidence_gaps(row["audit"])
        if opt.list and "audit" in row:
            out["audit_status"] = {k: row["audit"][k]["status"] for k in atlas["audit_fields"]}
        if inventory is not None:
            inputs = row.get("inputs")
            missing = None if not inputs else [i for i in inputs if folded(i) not in inventory]
            status = "partial" if row["input_scope"] == "paper" else "listed_inputs_available"
            if missing is None or missing:
                status = "unknown" if missing is None else "missing"
            out["inventory"] = {"status": status, "missing": missing, "scope": row["input_scope"]}
        if manuscript is not None:
            names = [row["name"], *methods[row["method_id"]]["aliases"]]
            out["method_name_mentioned"] = any(mentioned(name, manuscript) for name in names)
        return out

    subset = {row["method_id"] for row in selected}
    matched = [m for m in methods.values() if m["id"] in subset]
    summary = {
        "methods": len(matched), "configurations": len(selected),
        "families": {k: sum(m["family"] == k for m in matched) for k in atlas["families"]},
        "input_scopes": {k: sum(r["input_scope"] == k for r in selected) for k in atlas["input_scopes"]},
        "review_tables": {str(t): sum(t in (m["review"] or {}).get("tables", []) for m in matched) for t in (1, 4)},
    }
    audits = [row["audit"] for row in selected if "audit" in row]
    summary["audited"] = len(audits)
    gaps = [evidence_gaps(a) for a in audits]
    summary["configurations_with_gaps"] = sum(bool(g) for g in gaps)
    summary["audit_gaps"] = {k: sum(k in g for g in gaps) for k in atlas["audit_fields"]}
    summary["audit_status"] = {
        k: dict(Counter(a[k]["status"] for a in audits)) for k in atlas["audit_fields"]
    }
    related = [m for m in atlas["related"] if (not wants or {folded(m["id"]), folded(m["name"])} & wants)
               and (not opt.table or opt.table in m["review"]["tables"])
               and (not opt.search or folded(opt.search) in folded(m["name"] + " " + m["title"]))]
    if any([show_audit, opt.family, opt.representation, opt.input_scope, opt.task, opt.state, opt.adaptation]):
        related = []
    unmatched = [n for n in unmatched if not any(folded(n) in {folded(m["id"]), folded(m["name"])} for m in related)]
    summary["related_outside_count"] = len(related)
    if opt.summary:
        if opt.json:
            print(json.dumps({"summary": summary, "unmatched_requests": unmatched, "filtered_configurations": excluded}))
        else:
            print(f"{len(matched)} methods · {len(selected)} configurations · {len(related)} related works outside count")
            for key in ("families", "input_scopes", "review_tables"):
                print(key, " | ".join(f"{k} = {v}" for k, v in summary[key].items()))
            if audits:
                print(f"Audited configurations = {len(audits)}")
                print("Configurations with gaps =", summary["configurations_with_gaps"])
                print("Evidence gaps ·", " | ".join(f"{k} = {v}" for k, v in summary["audit_gaps"].items()))
                for k, counts in summary["audit_status"].items():
                    print(k, " | ".join(f"{tag} = {n}" for tag, n in counts.items()))
            if unmatched:
                print("Unmatched requests:", ", ".join(unmatched))
        return 0
    output = {k: v for k, v in atlas.items() if k not in {"records", "methods", "related"}}
    output.update({"methods": matched, "related": related, "summary": summary})
    output.update({"records": [present(row) for row in selected],
                   "unmatched_requests": unmatched, "filtered_configurations": excluded,
                   "checks": comparison_checks(selected)})
    if audits:
        output["checks"].append("Inspect entry, weights, split and protocol separately. File listings do not verify execution.")
    if opt.json:
        print(json.dumps(output, indent=2, ensure_ascii=False))
    else:
        if opt.list:
            print("Input labels:", ", ".join(atlas["input_labels"]))
        if show_audit and not opt.list:
            report_audits(output["records"], atlas, opt.markdown)
        if opt.markdown and selected:
            table(output["records"], atlas)
        for item in ([] if opt.markdown else output["records"]):
            line = " | ".join(str(item.get(k) or "unknown") for k in ("id", "name", "task", "state", "input_scope"))
            if "audit_status" in item:
                line += " | " + " · ".join(f"{k}={v}" for k, v in item["audit_status"].items())
            if opt.list and item.get("audit_gaps"):
                line += " | gaps=" + ",".join(item["audit_gaps"])
            print(line)
            if not opt.list:
                print("  Setting:", item["variant"])
                print("  Inputs:", ", ".join(item.get("inputs") or []) or "unknown")
                print("  Pocket:", item.get("adaptation") or "unknown")
                print("  Atom count:", item.get("size_rule") or "unknown")
                print("  Paper:", item.get("paper") or "unknown")
                print("  Caveat:", item["notes"])
                ref = item["evidence"]["inputs"]
                print("  Input evidence:", ref["status"], ref["locator"], ref["source"])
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
        if related and (opt.methods or opt.search or opt.table):
            for m in related:
                print(f"Related work (excluded from count) · {m['name']} · {m['note']} {m['paper']}")
        if unmatched:
            print("Unmatched requests:", ", ".join(unmatched))
        if excluded:
            print("Filtered configurations:", ", ".join(excluded))
        if opt.markdown:
            print(f"[Methods Explorer]({atlas['website']}#/methods) · [Review]({atlas['review']}) · {atlas['updated']}")
        else:
            print("Methods Explorer:", atlas["website"] + "#/methods", atlas["updated"])
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
