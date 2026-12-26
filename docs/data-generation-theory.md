# Data generation theory

This document describes the approved simulations for interpretation. The publication utilities do not generate data, fit models or certify the original generator source. All oracle quantities belong only to the stated teaching or truth views.

## Latent factors and purchase opportunities

Baseline customer latent vectors are normal with covariance

\[
\Sigma_{jk}=0.45^{|j-k|},\qquad \sigma(z)=1/(1+e^{-z}).
\]

Bounded traits use the logistic transform. Purchase propensity uses exp(0.5 z_6). A separate three-dimensional preference vector interacts with product affinity. At an eligible customer-day, the baseline opportunity intensity is

\[
\lambda_{it}=\frac{f}{30.4375}e^{0.5z_{i6}}(0.7+0.6\ell_i)
[1+0.4s_i\sin(2\pi m/12)]R_{it}e^{-0.08C_{i,t-1}},
\quad P(\text{purchase opportunity})=1-e^{-\lambda_{it}}.
\]

Here f is configured frequency, loyalty is ell, s is seasonal propensity and C counts prior known complaints. R is 1.3 when a completed historical product is due for replenishment, otherwise 1. Item selection weights combine product attractiveness, customer-product affinity, quality, price sensitivity, availability, seasonality and replenishment. Cancelled baskets do not update replenishment history. Campaign acceptance and later completed redemption are distinct events.

## Service and subscription outcomes

Noisy satisfaction combines product quality, delivery sensitivity, delay and damage, then clips to the rating range. Probabilistic returns and complaints depend on these quantities. The resulting observed relationships can be confounded.

With baseline opportunity hazard h0 = 1 - (1 - c)^(1/M), the conditional subscription hazard is

\[
h=\sigma(\operatorname{logit}(h_0)+0.7(0.5-q)+0.42C-0.25Cq+0.8F
+0.7(a-0.5)^2+0.2\sin(m/3)+\epsilon).
\]

q denotes commitment, C prior complaints, F known failures and a competitor attraction. A failed renewal adds a termination channel. A failed first charge instead creates a failed acquisition. This is a simplified billing-opportunity scenario, not a continuous-time fitted survival model. Follow-up and task eligibility follow the [churn definitions](churn-definitions.md).

## Treatment and contribution-value fixtures

Enterprise campaign truth describes latent acceptance intent, not potential seven-day purchase outcomes. Enterprise campaigns are excluded from causal exercises. G and K provide separate controlled randomized fixtures.

K defines CLV as present contribution conditional on retention. Baseline churn probability p0 and treated churn probability p1 produce potential churn outcomes through a common uniform draw. Null, favorable, adverse and heterogeneous effects are present; probabilities are clipped to the unit interval. With offer cost c,

\[
V_0=(1-p_0)CLV,\qquad V_1=(1-p_1)CLV-c,
\qquad \Delta V=(p_0-p_1)CLV-c=V_1-V_0.
\]

The teaching view contains baseline decision inputs and untreated value. Treated probability, exact effects, treated value and incremental oracle value remain in truth. This is not a predictor benchmark. Decision thresholds depend on the full action-specific costs and effects.

## Controlled mathematical families A–M

| Family | Controlled construction |
|---|---|
| A | Exact vectors, dot products, projections, cosine and orthogonality |
| B | Orthogonal factors with fixed spectra; full rank, singular and ill-conditioned matrices |
| C | Known linear mean, unequal feature scales, noise and logistic Bernoulli response; fixed optimization objectives |
| D | Known event probabilities and distribution laws, including correlated multivariate normal coordinates |
| E | Half-plane, logistic, radial, XOR and imbalanced class geometry with irrelevant noise |
| F | Sparse coefficients, correlated predictors, outliers and different sample sizes |
| G | Randomized treatment with one known effect and twenty true-null outcome effects |
| H | Low-rank signal plus measurement noise, factor truth and a fixed low-rank update |
| I | Known cluster populations with spherical, elongated, irregular, overlapping and unequal-density structure |
| J | Known Bernoulli probabilities, simulated calibrated/miscalibrated scores and poor ranking |
| K | Randomized retention decisions and explicit contribution-value identities |
| L | Chronological historical/future partitions with stable and controlled drift scenarios |
| M | Fixed derivatives, priors, graph/attention arithmetic, divergence, simplex and related-domain exercises |

H's noisy observed matrix can be full rank even when its clean signal is low rank. For centered data, covariance eigenvalues equal squared singular values divided by n-1. Orthogonality does not generally imply statistical independence. A p-value is not the probability that a hypothesis is true. Fixed mathematical examples do not demonstrate trained transfer, self-supervised or neural performance.

## Extension clicks and evaluation fixtures

Phase 0B separates retrieved candidates, actual exposures, judgments and actions. The [extension assumptions](phase0b/assumptions.md) provide the exact affinity, drift, price, seasonal, freshness and position-biased click laws. Uniform exploration supplies k/n inclusion probability and 1/n probability at a specific rank within an n-candidate set with k slots. Deterministic policies retain zero-support candidates. These probabilities are conditional on retrieval, not full-catalogue propensities.

Controlled ranking gains use

\[
DCG@K=\sum_{r=1}^K\frac{2^{g_r}-1}{\log_2(r+1)},\qquad NDCG@K=DCG@K/IDCG@K.
\]

Positive relevance for Recall@K means grade above zero within the judged candidate set. Ties use descending score then ascending item ID. The extension also provides original text/term counts, Bernoulli calibration, supported propensity weighting, explicit unsupported target mass, rare delayed-label examples and multilabel confusion identities. Known probabilities and judgments are teaching truth, never hidden shortcuts in ordinary predictors.
