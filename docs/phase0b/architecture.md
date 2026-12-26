# Phase 0B relational and availability architecture

## Discovery and advertising

The discovery graph is customer → session → request → eligible candidate → actual exposure → observed action → optional attributed transaction. Search adds query/filter/reformulation rows. Feed candidates link to product cards, articles, curated collections or promotions. Sessions are generated prospectively, independently of purchase creation. A request can have no results; a session can have no purchase or no click.

Unexposed candidates are not click negatives. Truth grades cover retrieved candidates, not the entire catalogue. Relevance differs from position-dependent click probability. Random exploration and deterministic logging policies have distinct conditional support. Keep request groups intact during sampling and evaluation.

The ad graph is advertiser → campaign → advertisement → request → eligible candidate → impression → click → CPC cost and optional conversion. Each exposure reserves one CPC for at most 120 seconds. A click converts that reservation into a charge when observed; no click releases it at the window end. Eligibility uses only request-time charged amounts and outstanding reservations. No auction is implemented. Bid and budget do not determine click labels.

Discovery conversions require an observed click and cart. Ad conversions require an observed click. Their alternative transactions reconcile customer, product, time and integer-paise price. The namespace alternative-commerce-0b.1 explicitly excludes an additive baseline-sales interpretation.

## Payments and moderation

Fictional payment attempts link accounts, devices, products and optional authorized transactions. Device links become available at the first observed customer-device attempt. new_device denotes that first pair observation; velocity_1h counts earlier customer attempts in the prior inclusive hour. Authorization results and transaction IDs are post-decision linkage fields and are excluded from the fraud feature allowlist. Refunds and disputes require prior authorized transactions.

Observed fraud adjudications arrive after 2–45 days and can differ from true fraud. Missing adjudications are unavailable, not negative. Maximum-window censoring marks an incomplete 45-day horizon even when an early adjudication already exists. Moderation annotations arrive after 1–3 days and majority adjudication after 4–14 days. Its maximum-window censoring similarly differs from early label availability. Safe category placeholders are not real harmful or personal content.

## Time and splits

Observation ends on 2025-03-31 23:59:59. Timestamps are UTC-naive millisecond values. Prospective schedules and fixed label-window ends can lie in the future; future realized events do not appear as observed history. The [schema](schema.json) defines every PK/FK, nullable field, table availability rule and task feature allowlist.

Click windows are 120 seconds; attributed conversion windows are seven days. Abandonment requires a complete ten-minute session window. Incomplete binary outcomes remain null. Join later facts only when both event and availability times permit them.

Train precedes February 2025, validation covers February and test begins March 2025. A training outcome window must end strictly before the next partition. Apply the relevant 120-second, seven-day, 45-day or 14-day embargo. Early-label cohorts need their own explicit availability-time definition. Repeated observations are dependent.

Cold-start customers have no extension discovery history before test but can be established baseline accounts. Newly launched products provide product cold start. Search intent/category groups are split-disjoint. Moderation template families, customers and conversations are split-disjoint. Shared vocabulary remains a limitation. Use customer/query/conversation-aware uncertainty estimates instead of treating repeated rows as independent.
