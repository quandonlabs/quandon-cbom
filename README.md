# quandon-cbom

> **Assertion this repository will satisfy:**
> `quandon-cbom` detects **100% of the 50-pattern seeded corpus with zero false negatives**,
> and publishes its false-positive rate alongside that figure.

![recall](https://img.shields.io/badge/corpus_recall-0%25-lightgrey)
![false positive rate](https://img.shields.io/badge/false_positive_rate-not_yet_measured-lightgrey)

A static analysis scanner that finds cryptographic assets in Python source, emits a
[CycloneDX 1.7](https://cyclonedx.org/specification/overview/) Cryptography Bill of Materials,
and scores every asset against
[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) (final, 27 October 2026).

## Why this exists

Every commercial crypto-discovery tool reports what it found. None of them publish what they
miss. This one publishes both numbers, measured against a corpus that is public and auditable:
[`quandon-corpus`](../../../quandon-corpus).

## Status

Stage 1, week 0. Scaffold only. The recall badge reads 0% and that is correct.

## Measurement

`make measure` runs the scanner against the seeded corpus and reports:

- **Recall** - positives detected / positives seeded. Gate requires 100%.
- **False-positive rate** - negative controls flagged / negative controls seeded.

CI fails on recall regression. A bare recall percentage is never published without
the false-positive rate beside it.

## Licence

Apache-2.0.
