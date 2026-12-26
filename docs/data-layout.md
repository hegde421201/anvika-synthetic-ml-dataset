# Data layout

| Root | Files | Meaning |
|---|---:|---|
| Phase 0.1 synthetic, mathematical and truth roots together | 443 | Approved enterprise history and controlled A–M fixtures |
| Phase 0B small root | 54 | 44 Parquet tables and ten controlled fixture files |
| Total | 497 | Exact approved data inventory |

The exact paths are listed in the [publication manifest](../publication-manifest.json). Row counts apply to CSV data rows excluding the header and Parquet metadata rows. JSON metadata and compressed NumPy NPZ truth arrays have null row counts because they are not single tabular record files. A fragment's row count is not the total for a multi-fragment table.

```text
data/phase-0.1/
  synthetic/small/<table>/part-*.parquet
  mathematical/small/<fixture-family>/*
  ground_truth/small/<table-or-mathematical-truth>/*
data/phase-0b/small/
  inputs/<table>.parquet
  outcomes/<table>.parquet
  truth/<table>.parquet
  fixtures/*.csv
  fixtures/metric_truth.json
```

Read multiple baseline fragments as one logical table without rewriting or repartitioning the publication. Phase 0B uses one file per table. Keep filenames and directories intact when redistributing an unchanged copy.

Phase 0.1 [table definitions](data-dictionary.md), [mathematical fixture definitions](mathematical-datasets.md), and Phase 0B [schema](phase0b/schema.json) and [dictionary](phase0b/data-dictionary.md) describe their contents. Baseline final-state master attributes, labels and truth are not automatically safe historical predictors. Apply the [leakage contract](data-leakage-prevention.md).
