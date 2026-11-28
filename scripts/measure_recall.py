#!/usr/bin/env python3
"""Measure recall and false-positive rate against the seeded corpus.

The corpus lives in its own repository. This looks, in order, at:
  1. $QUANDON_CORPUS                       (explicit override)
  2. ../quandon-corpus/corpus/manifest.json (sibling checkout - the normal case)
  3. ./corpus/manifest.json                 (vendored or submodule, later)

Week 0: no patterns are implemented, so this reports 0% honestly and exits 0.
It runs from the first commit so the number is never invented later.
"""
from __future__ import annotations
import json, os, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CANDIDATES = [
    pathlib.Path(os.environ["QUANDON_CORPUS"]) if os.environ.get("QUANDON_CORPUS") else None,
    ROOT.parent / "quandon-corpus" / "corpus" / "manifest.json",
    ROOT / "corpus" / "manifest.json",
]


def find_manifest() -> pathlib.Path | None:
    for p in CANDIDATES:
        if p and p.exists():
            return p
    return None


def main() -> int:
    manifest = find_manifest()
    if manifest is None:
        print("recall 0.0% (0/0), false-positive rate n/a")
        print("::notice::Corpus manifest not found. Clone quandon-corpus as a sibling "
              "directory, or set QUANDON_CORPUS to its manifest.json.")
        return 0
    print(f"corpus: {manifest}")
    data = json.loads(manifest.read_text())
    pos = [p for p in data["patterns"] if p["kind"] == "positive"]
    neg = [p for p in data["patterns"] if p["kind"] == "negative"]
    impl = [p for p in pos if p.get("implemented")]
    detected = [p for p in pos if p.get("detected") is True]
    flagged = [n for n in neg if n.get("detected") is True]
    recall = 100.0 * len(detected) / len(pos) if pos else 0.0
    fpr = 100.0 * len(flagged) / len(neg) if neg else 0.0
    print(f"recall {recall:.1f}% ({len(detected)}/{len(pos)} positives, "
          f"{len(impl)} implemented)")
    print(f"false-positive rate {fpr:.1f}% ({len(flagged)}/{len(neg)} controls)")
    floor_file = ROOT / ".recall-floor"
    floor = float(floor_file.read_text().strip() or 0) if floor_file.exists() else 0.0
    if recall < floor:
        print(f"::error::Recall regressed: {recall:.1f}% < floor {floor:.1f}%")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
