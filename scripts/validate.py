#!/usr/bin/env python3
"""Validate the neuroconjectures dataset.

Checks that every conjecture is well-formed, tagged only with controlled
vocabulary terms, and cites only references present in references.json.

Usage:  python3 scripts/validate.py [--quiet]
Exit code 0 if the dataset is valid, 1 otherwise.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

REQUIRED_TEXT = ["title", "card", "claim", "stakes", "evidence", "falsifier", "test"]
FACETS = {
    "domains": "domains",
    "regions": "regions",
    "species": "species",
    "scales": "scales",
    "modalities": "modalities",
}
ID_RE = re.compile(r"^NC-\d{4}$")
# A conjecture must commit to something an experiment could contradict.
HEDGES = ("may be involved", "plays a role", "is important for", "is related to")


def load(name):
    with open(DATA / name, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    quiet = "--quiet" in sys.argv
    tax = load("taxonomy.json")
    refs = load("references.json")["references"]
    entries = load("conjectures.json")["conjectures"]

    vocab = {f: {t["id"] for t in tax[key]} for f, key in FACETS.items()}
    statuses = {s["id"] for s in tax["statuses"]}

    errors = []
    seen_ids = set()
    for e in entries:
        cid = e.get("id", "<missing id>")

        if not ID_RE.match(cid):
            errors.append(f"{cid}: id must match NC-0000")
        if cid in seen_ids:
            errors.append(f"{cid}: duplicate id")
        seen_ids.add(cid)

        for field in REQUIRED_TEXT:
            if not e.get(field, "").strip():
                errors.append(f"{cid}: missing or empty '{field}'")

        if e.get("status") not in statuses:
            errors.append(f"{cid}: status {e.get('status')!r} not in taxonomy")

        for facet, allowed in vocab.items():
            tags = e.get(facet) or []
            if not tags:
                errors.append(f"{cid}: no {facet} tagged")
            for t in tags:
                if t not in allowed:
                    errors.append(f"{cid}: {facet} term {t!r} not in taxonomy")
            if len(tags) != len(set(tags)):
                errors.append(f"{cid}: duplicate terms in {facet}")

        tr = e.get("tractability") or {}
        if tr.get("effort") not in {t["id"] for t in tax["efforts"]}:
            errors.append(f"{cid}: tractability.effort {tr.get('effort')!r} not in taxonomy")
        req = tr.get("requires") or []
        if not req:
            errors.append(f"{cid}: tractability.requires is empty "
                          f"(use 'none-special' if nothing gates the test)")
        allowed_req = {t["id"] for t in tax["requires"]}
        for r in req:
            if r not in allowed_req:
                errors.append(f"{cid}: tractability.requires term {r!r} not in taxonomy")
        if "none-special" in req and len(req) > 1:
            errors.append(f"{cid}: 'none-special' cannot be combined with other requirements")

        cited = e.get("refs") or []
        if not cited:
            errors.append(f"{cid}: no references")
        for p in cited:
            if p not in refs:
                errors.append(f"{cid}: reference {p} not in references.json")

        title = e.get("title", "")
        if title.endswith("?"):
            errors.append(f"{cid}: title is a question; entries must be claims")
        low = title.lower()
        for h in HEDGES:
            if h in low:
                errors.append(f"{cid}: title hedges ({h!r}); state a testable claim")

    orphans = sorted(set(refs) - {p for e in entries for p in (e.get("refs") or [])})
    for p in orphans:
        errors.append(f"reference {p} is not cited by any conjecture")

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for err in errors:
            print("  -", err)
        return 1

    if not quiet:
        print(f"OK: {len(entries)} conjectures, {len(refs)} references, "
              f"{sum(len(v) for v in vocab.values())} vocabulary terms")
        for facet in FACETS:
            counts = {}
            for e in entries:
                for t in e[facet]:
                    counts[t] = counts.get(t, 0) + 1
            top = ", ".join(f"{k}={v}" for k, v in
                            sorted(counts.items(), key=lambda kv: -kv[1])[:5])
            print(f"  {facet:11s} {len(counts):2d} terms used | {top}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
