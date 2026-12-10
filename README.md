# LinguaLabel Works — Data Quality Kit

A lightweight, local-first bilingual dataset auditing prototype for localization and AI data preparation. Built as a public portfolio demonstration for [LinguaLabel Works](https://lingualabelworks.in/).

## Features
- Missing fields and malformed CSV records
- Duplicate identifiers and normalized bilingual text pairs
- Identical cross-language text and unusual length ratios
- Language-pair counts and machine-readable JSON reports
- No external Python packages, network calls or API keys

## Quick start
Requires Python 3.10 or newer. From the repository root:

```sh
python audit.py examples/demo.csv --output report.json
python -m unittest discover -s tests -v
```

CSV columns: `id,source,target,source_lang,target_lang`. Use UTF-8 and quote fields containing commas. Exit codes: 0 clean, 1 review flags, 2 input/output error. The synthetic demo intentionally produces two flagged records.

## Limitations
Flags are review hints, not proof of translation errors. Language tags are supplied by the input, not automatically detected. This prototype does not assess semantic accuracy or annotation correctness. Reports omit source and target text but may still contain sensitive language metadata. Do not publish client data or confidential reports.

## Project status and rights
Independent AI-assisted portfolio prototype; no claim of production deployment or client endorsement. Example sentences are synthetic. No third-party datasets are bundled. See LICENSE for the proposed rights notice; the publisher should confirm ownership before publication.

Website: https://lingualabelworks.in/

## Hindi, English and Urdu script check

```sh
python audit.py examples/urdu-demo.csv
```

The synthetic sample has three records. Record 2 is flagged because its
target is tagged `ur-PK` but uses Devanagari. The check expects Latin for
`en`, Devanagari for `hi`, and Arabic script for `ur`, including regional
tags. It flags a field when it contains letters and the expected script is
absent. Romanized Hindi or Urdu can therefore trigger a flag. Use the report
to prioritize human review.
