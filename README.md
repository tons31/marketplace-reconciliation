# Marketplace Reconciliation
An independent offline prototype for matching a marketplace SKU and color to a catalog variant. Normalization handles separators, case, and supported color aliases. Ambiguous candidates go to manual review. This community project has no affiliation with or endorsement from OpenAI.

## Quick start
Use Python 3.10+ and run `python benchmark.py` from this directory. It compares the status and identifier on 168 invented scenarios. Run `python -m unittest discover -s tests -v` for the smoke suite. Rebuild deterministic fixtures with `python datasets/generate.py`. All commands use the standard library.

## Use and limitations
Import reconcile from src.reconcile and pass a record with sku/color plus catalog rows with id/sku/color. The returned status is matched, no_match or manual_review. A catalog collision requires manual review. Results on generated scenarios do not estimate production accuracy. The notebook illustrates the same local code. The source MIT notice is preserved; review data terms separately.

## Attribution and licensing
Code and documentation: MIT, © 2026 Toni Hadi Prasetyo. Data: the JSON and JSONL fixture files in datasets/. Marketplace Reconciliation development dataset, version 0.1.1, © 2026 Toni Hadi Prasetyo. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Identify any changes when sharing adapted data. See LICENSE-DATA and CITATION.cff.
