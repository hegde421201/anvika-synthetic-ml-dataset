# Anvika Beauty Labs - Synthetic ML Dataset

**Author:** Ganesh Rama Hegde · **License:** [CC BY 4.0](LICENSE.md) · **Publication version:** 1.0.0

Anvika Beauty Labs is a fictional cosmetics and personal care company. All records are synthetically generated for independent educational and mathematical research.

No actual customer records, confidential employer information or proprietary operational data are used.

This dataset-only publication preserves **497 approved files** without changing their names, paths, formats or contents: 443 files from Phase 0.1 (dataset 0.1.1, schema 1.1.0) and 54 files from Phase 0B (0b.1.0). Its 52,353,694 data bytes include 389 Parquet, 63 CSV, 43 JSON and two NumPy NPZ files. Simulation truth remains isolated. No models are supplied or trained here.

## Seven supported problems

| Problem | Starting data | Interpretation |
|---|---|---|
| Customer churn prediction | Phase 0.1 monthly snapshots and dated purchase/subscription history | Separate 90-day retail inactivity and 30-day subscription churn targets |
| Recommendation systems | Phase 0B requests, candidates, product attributes and exposures | Unexposed candidates are unlabeled for clicks; oracle candidate relevance is a separate controlled task |
| Feed ranking | Feed sessions, content catalogue, positions and actions | Relevance differs from position-biased clicks, dwell, saves and carts |
| Search ranking | Queries, filters, reformulations, candidates and relevance judgments | Includes exact, semantic-template, misspelling, ambiguous and no-result cases |
| Ad-click prediction | Fictional ads, eligible impressions, clicks and CPC costs | Probabilistic clicks, conditional logging probabilities, budgets and delayed conversions |
| Fraud detection | Fictional payment authorizations, devices and delayed adjudications | Rare true fraud differs from noisy observed confirmation; missing future labels are not negatives |
| Harmful content detection | Original template-based reviews, comments and community posts | Four safe abstract policy labels, annotation disagreement and delayed adjudication; no realistic robustness claim |

## Start here

Read the [dataset card](DATASET_CARD.md), [directory map](docs/data-layout.md), [Phase 0.1 dictionary](docs/data-dictionary.md), [Phase 0B dictionary](docs/phase0b/data-dictionary.md) and [leakage rules](docs/data-leakage-prevention.md). [Mathematical fixtures A–M](docs/mathematical-datasets.md) provide controlled algebra, probability, optimization, calibration, causal-decision and drift exercises.

```text
data/
  phase-0.1/
    synthetic/small/       observed enterprise tables and snapshot targets
    mathematical/small/    controlled fixtures A through M
    ground_truth/small/    oracle latent variables, potential outcomes and fixture truth
  phase-0b/small/
    inputs/                requests, catalogues, candidates and exposures
    outcomes/              observed actions, transactions and delayed labels
    truth/                 latent variables and structural probabilities
    fixtures/              explicitly controlled evaluation exercises
```

The baseline contains 10,000 customers over 2024–2025. Phase 0B selects 300 existing customer IDs and simulates December 2024 through March 2025: 4,800 sessions, 61,200 candidates, 20,528 discovery impressions, 3,000 authorization attempts and 900 posts. It is a small educational sample, not a representative population.

## Keep observations, labels and truth separate

Oracle risk, affinity, exact treatment effects, potential outcomes, candidate relevance and structural click probabilities must not be used as predictor inputs in ordinary ML experiments. Fixtures that intentionally expose probabilities, scores or judgments are teaching instruments, not ordinary prediction benchmarks. The Phase 0B [schema and task feature allowlists](docs/phase0b/schema.json) specify the permitted predictor views. Master tables can contain final-state fields; their presence does not make them valid historical features.

**Phase 0B transactions are an alternative simulation scenario, not additional baseline sales.** Never append them to the baseline order ledger or claim them as incremental sales. Their namespace and transaction IDs make this separation explicit.

Use chronological splits, task-specific follow-up windows and customer/query/conversation-aware evaluation. Null labels are not zero. Read [churn definitions](docs/churn-definitions.md), [statistical assumptions](docs/statistical-assumptions.md) and [limitations](docs/limitations.md) before an experiment.

## Verify the publication

Python 3.12 can verify file counts, exact sizes, SHA-256 hashes, public file inventory and local documentation links with the standard library:

```console
python scripts/verify_publication.py
```

For row-count checks, install the small verification dependency and add `--rows`. Add `--git` to check Git exclusions and staged data bytes in a local repository.

```console
python -m pip install -r requirements-verification.txt
python scripts/verify_publication.py --rows --git
```

The [publication manifest](publication-manifest.json) is a byte-preserving inventory compared with the approved source manifests. It is **not a new certification of the original generator source code**. Original certification artifacts and review archives are not part of this public repository.

## Publication and reuse

The confirmed Kaggle destination is `hegde421201/anvika-synthetic-ml-dataset`. [Manual GitLab and Kaggle instructions](docs/publication-guide.md) include a clean upload-folder builder. No push or upload runs automatically. See the [excluded-content policy](docs/excluded-content.md), [change log](CHANGELOG.md), [license](LICENSE.md) and [research disclaimer](DISCLAIMER.md).
