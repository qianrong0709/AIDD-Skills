"""Compact terminal views of live AIDD-Skills commands. No bundled output or extra libraries."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import textwrap

SKILLS = Path(__file__).resolve().parents[1] / "skills"


def query(script, *args):
    proc = subprocess.run([sys.executable, str(SKILLS / script), *args],
                          stdout=subprocess.PIPE, encoding="utf-8")
    if proc.returncode:
        if proc.stdout:
            for warning in json.loads(proc.stdout).get("warnings", []):
                print(warning, file=sys.stderr)
        raise SystemExit(proc.returncode)
    return json.loads(proc.stdout)


def compare(args):
    print("Available   " + args.available.replace(",", " + "), flush=True)
    result = query("pocketlens/scripts/pocketlens.py", *args.methods,
                   "--available", args.available, "--list", "--json")
    if result["unmatched_requests"]:
        raise SystemExit("Unknown names: " + ", ".join(result["unmatched_requests"]))
    rows = result["records"]
    if not rows:
        raise SystemExit("No matching configurations.")
    print()
    print(f"{'Configuration':22}  Missing inputs")
    matches = 0
    for row in rows:
        check = row["inventory"]
        if check["status"] == "listed_inputs_available":
            value = "All listed inputs present"
            matches += 1
        elif check["status"] == "missing":
            value = ", ".join(check["missing"])
        else:
            value = check["status"] + " input evidence"
        print(f"{row['id']:22}  {value}")
    print()
    print(f"{matches} of {len(rows)} match the input list. Check pocket origin and size rules.")


def trace(args):
    print("Following publication links for " + args.doi, flush=True)
    result = query("aidd-papertracker/scripts/papers.py", "watch", "--doi", args.doi,
                   "--follow", "--format", "json")
    papers = {p["doi"]: p for p in result["papers"]}
    doi = args.doi.lower()
    if doi not in papers:
        raise SystemExit("No record returned for " + doi)
    primary = papers[doi]
    print()
    print(textwrap.fill(" ".join(primary["title"].split()), width=68))
    print()
    print(f"{'Record':16}  {'Date':12}  DOI")
    group = next((g for g in result["linked_records"] if doi in g), [])
    for key in [doi] + [k for k in group if k != doi]:
        paper = papers.get(key, {})
        label = paper.get("source") or "Linked DOI"
        if paper.get("version"):
            label += " v" + str(paper["version"])
        print(f"{label:16}  {paper.get('date') or 'Unknown':12}  {key}")
    print()
    if group:
        print(f"{len(group)} DOI records in one linked group. Review versions together.")
    else:
        print("No explicit link found. Publication status remains unresolved.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(required=True)
    cmp = cmds.add_parser("compare", help="Check available inputs against the offline catalog")
    cmp.add_argument("methods", nargs="*", default=["Apo2Mol", "TargetDiff", "MolCRAFT", "DiffSBDD"])
    cmp.add_argument("--available", default="Prepared protein pocket,Ligand atom count")
    cmp.set_defaults(run=compare)
    follow = cmds.add_parser("trace", help="Follow explicit DOI links online")
    follow.add_argument("doi", help="Bare DOI, e.g. 10.1101/2023.08.02.551720")
    follow.set_defaults(run=trace)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
