# Phase 0B public guide

Phase 0B version 0b.1.0 extends six tasks while keeping baseline churn separate: recommendation, feed ranking, search ranking, ad-click prediction, fraud detection and harmful content detection. It contains 44 Parquet tables and ten controlled fixture files. No approved file was regenerated for publication.

Read the [table dictionary](data-dictionary.md), [machine-readable schema and feature allowlists](schema.json), [architecture](architecture.md) and [simulation assumptions](assumptions.md). The shared [dataset card](../../DATASET_CARD.md), [leakage rules](../data-leakage-prevention.md) and [limitations](../limitations.md) govern interpretation.

The input root holds prospective sessions, catalogues, candidates and exposures. The outcome root holds observed actions, costs, transactions and available labels. The truth root holds latent affinities, structural probabilities, potential outcomes and simulator labels. The fixture directory deliberately exposes some teaching probabilities and judgments; it is not an ordinary predictor benchmark.

All alternative transactions use the namespace alternative-commerce-0b.1. They must not be appended to baseline sales. Existing customer/product/channel IDs establish identity without making the scenarios additive.
