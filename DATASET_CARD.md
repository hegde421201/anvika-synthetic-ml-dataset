# Dataset card

## Identity and intended use

**Title:** Anvika Beauty Labs - Synthetic ML Dataset. **Author:** Ganesh Rama Hegde. **License:** [CC BY 4.0](LICENSE.md). **Kaggle ID:** `hegde421201/anvika-synthetic-ml-dataset`.

Anvika Beauty Labs is a fictional cosmetics and personal care company. All records are synthetically generated for independent educational and mathematical research.

No actual customer records, confidential employer information or proprietary operational data are used.

Use the data for controlled mathematical exercises, relational data engineering, temporal label design, metric checks and educational experiments. The seven tasks are customer churn prediction, recommendation systems, feed ranking, search ranking, ad-click prediction, fraud detection and harmful content detection. No real-world performance claim follows from any score on these synthetic samples.

## Composition and provenance

Publication 1.0.0 contains only approved small-profile releases. Phase 0.1 has 443 files, dataset version 0.1.1 and schema 1.1.0. Phase 0B has 54 files, version 0b.1.0. The [manifest](publication-manifest.json) records each relative path, byte size, SHA-256 hash, format, row count where applicable and source dataset version. The public copy preserves all 497 original data files byte for byte. Documentation was reviewed for publication; no approved data was regenerated, flattened, repartitioned, merged or converted.

Phase 0.1 contains 10,000 customers, 140 products, ordinary orders and items, subscriptions and billing, service history, campaigns, monthly snapshots and separate truth. Its calendar spans 2024–2025. Phase 0B reuses 300 customer IDs, all 140 product IDs and two digital channel IDs. It covers 2024-12-01 through 2025-03-31. Its 44 tables contain 4,800 sessions, 5,471 discovery requests, 61,200 candidates, 20,528 discovery exposures, 2,805 ad impressions, 3,000 payment attempts and 900 moderation posts. Ten additional controlled fixture files complete its 54-file inventory.

CSV fixtures, Parquet tables, JSON metadata and two NumPy NPZ truth files keep their approved encodings and layouts. Enterprise money uses integer paise, except documented floating snapshot averages. Mathematical K uses floating INR for contribution-value exercises. Baseline calendar dates and naive simulation timestamps are not actual locations or customer identities. Phase 0B timestamps use its documented UTC-naive convention.

## Outcomes and ground truth

Churn targets distinguish subscription termination from retail inactivity. Retail follow-up stops on 2025-12-10 because of the 21-day purchase-observation reserve; subscription follow-up ends on 2025-12-31. Missing or incomplete targets remain null. Failed first-charge subscription acquisitions are not churn.

Discovery logs actual exposure separately from retrieved candidates. Clicks are Bernoulli outcomes with affinity, temporal preference, price, seasonality, channel, freshness, position bias and noise. Recommendation/feed oracle grades and search judgments differ from observed clicks. Ads use fixed CPC accounting, prospective budget reservations and explicit attribution windows, without an auction. Fraud truth is rare and probabilistic; observed confirmations are noisy and arrive after 2–45 days. Moderation provides four safe abstract labels, three annotator votes, confidence, disagreement and later majority adjudication.

Oracle variables remain in truth roots or explicitly marked controlled fixtures. They must not enter ordinary predictor inputs. Observed outcome tables must be joined only when their facts are available at the prediction cutoff. Authorization results, refunds, disputes and later adjudication are not authorization-time features. Missing fraud or moderation adjudications are not negative examples.

**Phase 0B commerce is an alternative simulation scenario, not additional baseline sales.** It must not be added to baseline orders. The shared IDs establish identity, not additive transaction totals.

## Splits and evaluation

Use [temporal and leakage rules](docs/data-leakage-prevention.md). Customer snapshots and repeated requests are dependent. Phase 0B training precedes 2025-02-01, validation covers February and test begins 2025-03-01. Apply a full outcome-window embargo at each boundary. Use complete seven-day conversion follow-up, 45-day mature fraud follow-up and 14-day mature moderation follow-up, or explicitly define a different availability-time cohort. Click follow-up is 120 seconds.

Cold-start customers have no earlier extension discovery history; they can still be established baseline accounts. Newly launched products supply product cold-start cases. Search intent/category groups are split-disjoint. Moderation template families, customers and conversations are split-disjoint. Preserve request groups and account for customer/query/conversation clusters in evaluation. Do not use unexposed candidates as click negatives. Conditional exposure probabilities do not identify unsupported or full-catalogue policy values.

## Limitations and exclusions

This is a small, artificial population. Behavior, prices, operational rules, effects and costs are assumptions. Event rates are not real-world prevalence estimates. Demographic segments are fictional scenario attributes. The data does not establish fairness, causal transportability, clinical safety, commercial effectiveness or fraud-detection capability. Template text with safe placeholders does not establish language understanding or moderation robustness.

The release omits private reference materials, course-specific audits, local development artifacts, original review archives, credentials, test logs and unapproved larger profiles. Original source-code certifications remain separate. Publication integrity checks confirm the approved bytes, not the correctness of a newly certified generator. Read the [full limitations](docs/limitations.md) and [research disclaimer](DISCLAIMER.md).

## Attribution

Cite Ganesh Rama Hegde, *Anvika Beauty Labs - Synthetic ML Dataset*, publication 1.0.0, data versions 0.1.1 and 0b.1.0, [CC BY 4.0](LICENSE.md). Identify changes when distributing derived material.
