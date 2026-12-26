# Statistical assumptions

All distributions and business rules are educational assumptions. The approved small releases use seed 42. They contain dependent repeated observations, confounding, noise, missingness and administrative observation cutoffs. They are not random samples from an actual commercial population.

## Baseline enterprise scenario

Customer latent normals use covariance Sigma[j,k] = 0.45^abs(j-k). Bounded traits use a logistic transformation. Product attractiveness, quality, affinity, replenishment and seasonal terms influence purchase choices. Purchase opportunities depend on loyalty, seasonality, prior complaints and replenishment, with additional random variation. Cancelled baskets do not replenish completed-product history.

Service quality, package damage and delivery affect noisy satisfaction, returns and complaints. These associations are not causal estimates from observed customer covariates. Some customer-category names are administrative negative controls, independent of latent behavior. Missing income is a synthetic missing-completely-at-random scenario; do not fill it from hidden traits.

Subscription termination depends on latent commitment, known complaints, payment failures, competitor attraction and seasonality. Failed first-charge acquisitions are distinct from churn. The configured baseline hazard does not force the observed marginal event rate. Tenure, billing cadence, acquisition time and competing causes change exposure and outcome rates.

Enterprise campaigns mix randomized and risk-targeted assignment. Their latent acceptance intent is not a potential purchase-window outcome. They are excluded from causal exercises. A common seven-day observed purchase outcome is descriptive and censored when follow-up is incomplete. Controlled causal fixtures G and K are separate. Nominal baseline campaign budgets are metadata and are not the enforced CPC budgets in Phase 0B.

## Extension scenarios

Phase 0B affinity and product vectors are independent three-dimensional normal draws, with separate drift. A long-tail popularity sampler supplies eligible candidates. Position-dependent Bernoulli clicks differ from candidate relevance. A 30% configured exploration share provides positive conditional exposure probability within eligible retrieved sets; deterministic traffic retains unsupported candidates with zero exposure probability. Retrieval probabilities are not full-catalogue exposure propensities.

Ad labels depend on latent/user-product and position effects, not directly on bid or budget. CPC eligibility reserves funds prospectively and charges only observed clicks. Discovery and ad conversions are delayed, rare and window-specific. Their transactions are alternative scenarios, not additive baseline sales.

Fraud uses overlapping probabilistic risks and controlled test-period drift. Observed confirmation can disagree with true fraud. Label delays are 2–45 days. Missing future labels are unavailable, not negative. A cohort with an early adjudication is different from a cohort with a complete 45-day maximum window. Moderation labels are generated from safe original templates with annotator noise and delayed majority adjudication. Template isolation does not establish linguistic generalization.

The [extension assumptions](phase0b/assumptions.md) state exact coefficients, proposal rates, delays and costs. The [theory](data-generation-theory.md) and [limitations](limitations.md) describe controlled interpretation. Statistical sanity checks and algebraic fixture identities do not demonstrate real-world model performance.
