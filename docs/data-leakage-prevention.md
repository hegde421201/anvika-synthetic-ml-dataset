# Data leakage prevention

Use facts available at the prediction cutoff. An event date and its label-availability date can differ. A future adjudication, later refund or end-state master field is not a historical predictor. Null labels are not negative labels.

## Baseline feature construction

Include completed, noncancelled orders only through observation time. Apply the same cutoff to billing, reviews, returns, ticket creation, actual delivery, loyalty transactions and campaign assignment/redemption. Exclude final customer status, final loyalty tier, final subscription status and final product status from historical feature views. Snapshot label, eligibility and censoring columns must not enter an ordinary feature matrix. Keep customer IDs for grouping and evaluation, rather than treating them as unexplained numeric predictors.

Use 30-day subscription and 90-day retail labels with independent observation endpoints. A training label window must end strictly before the next partition starts. Use customer-disjoint chronological cohorts when evaluating transfer to unseen customers, and cluster repeated snapshot rows by customer. Do not randomly split individual dependent monthly rows and present them as independent test observations.

## Phase 0B feature contracts

The [schema](phase0b/schema.json) includes explicit task feature allowlists. Inputs, outcomes and truth are separate roots, but a table's root alone does not certify every field as a pre-decision feature. Authorization status and transaction linkage, for example, are excluded from the fraud feature view. Fraud investigation, dispute, refund and adjudication facts arrive after the authorization and must not enter authorization-time predictors.

Oracle affinities, drift vectors, true relevance, structural probabilities, random draws, potential outcomes, true fraud and hidden moderation labels are prohibited as ordinary predictors. Controlled mathematical fixtures deliberately expose oracle quantities for arithmetic exercises; do not present those exercises as predictor benchmarks.

Candidates are not exposures. Unexposed products are not click negatives. Sample negatives only from eligible observed non-click exposures with complete follow-up; preserve request groups and sampling weights. Inclusion probability and probability at a specific rank are different. A deterministic zero-probability candidate supplies no supported off-policy estimate. Logged probabilities are conditional on retrieved sets, not the full catalogue.

## Split and follow-up rules

Phase 0B train precedes 2025-02-01, validation covers February and test starts 2025-03-01. At each boundary apply strict horizon embargo: 120 seconds for clicks, seven days for conversions, 45 days for complete maximum-window fraud follow-up and 14 days for complete maximum-window moderation follow-up. Early available labels may form a separately defined availability-time cohort. Do not confuse that with complete maximum follow-up.

Discovery rows can repeat customers chronologically; account for customer clusters. Flagged cold-start customers have no earlier extension discovery history. Search query intent/category groups are disjoint between partitions. Moderation template families, customers and conversations are all disjoint. Keep these groups intact in sampling, tuning and uncertainty estimates. The [extension architecture](phase0b/architecture.md) explains the joins and availability contract.
