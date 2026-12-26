# Churn definitions

Subscription churn is a dated end of an acquired subscription. Cause rows distinguish voluntary cancellation, payment-associated involuntary termination and non-renewal. Scope rows distinguish partial subscription churn from complete subscription churn. A cause and a scope row can refer to the same termination; do not count them as two terminated subscriptions. Retail purchases can continue after a subscription ends.

`subscription_churn_next_30_days` is 1 when a subscription active at observation ends in the open-left, closed-right interval (observation, observation + 30 days]. It is 0 when no such subscription ends and full follow-up exists. It is null when no subscription is active or coverage is incomplete. Subscription observation ends on 2025-12-31.

`retail_inactivity_next_90_days` is 1 when an otherwise eligible customer makes no completed ordinary purchase in (observation, observation + 90 days]. It is 0 when at least one completed purchase occurs. The customer needs a completed purchase within the prior 180-day observation window. No-history customers are not assigned fabricated inactivity labels. The label is null when eligibility or full future coverage is absent.

Ordinary purchases are suppressed in the final 21 days for operational follow-up. Reliable purchase observation therefore ends on **2025-12-10**, independently of subscription coverage. This is an administrative boundary, not genuine customer attrition. A 90-day window starting 2025-09-11 is fully covered; one starting 2025-09-12 is not. Monthly September–December 2025 retail labels are censored. Subscription coverage remains independently valid through its own endpoint.

A failed first subscription charge is a failed acquisition, not churn. It has no acquired-subscription exposure, churn event or risk row. A paid acquisition followed by same-day cancellation is a real lifecycle event, but it has no active month-end exposure when activation and termination coincide. Cancelled shopping baskets do not update completed-product replenishment history.

Use the explicit eligibility and censoring fields. Null labels are not zeros. Baseline configured hazards do not impose an exact observed prevalence. Preserve customer dependence and task-specific embargoes in [evaluation](data-leakage-prevention.md).
