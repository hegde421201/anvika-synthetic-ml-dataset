# Phase 0B simulator assumptions and limitations

## Discovery and relevance

User affinity and product vectors are independent three-dimensional standard normal draws. User drift vectors have standard deviation 0.6. With elapsed fraction t, affinity is a dot v / sqrt(3) and temporal preference is t times d dot v / sqrt(3). Popularity weights are (product index + 1)^(-0.85). Candidate retrieval samples without replacement with these weights among launch/retirement/filter-eligible products. It is a fixed synthetic logging instrument, not a recommendation model.

Recommendation/feed relevance grades use affinity plus temporal preference with cut points -0.5, 0.25 and 1. Search grades are 3 for the intended product, 2 for category match, 1 for shared texture and 0 otherwise. These judgments do not depend on display position. Semantic intent uses original category vocabulary and a hidden intended product; no embedding, BM25 or language model is built. Search includes exact names, category/price filters, misspellings, ambiguous text, reformulations and deliberately impossible no-result filters.

The discovery click law is

\[
p_{click}=\sigma(-1.25+0.55a+0.4d_t+0.25g+q+s+f+h+\epsilon)\,r^{-0.65},
\]

where q=-0.3 log(1+price_paise/30000), s=0.25 sin(day_of_year/25+product_index), f=0.2 exp(-days_since_launch/60), h=0.1 for mobile and -0.05 otherwise, and epsilon is N(0,0.2²). A uniform draw produces the Bernoulli click. Multiple latent and public factors contribute; no one public field determines the label. Truth stores each component, click probability and uniform draw. Position bias is separate from relevance.

A clicked item has cart probability 0.3 and, conditional on a cart, purchase proposal probability 0.3. Purchases are delayed by 1–7 days plus a small offset and are attributed only inside the seven-day window while the product remains active. Saves occur with probability 0.18; dwell is 1–179 seconds. Purchases and carts are not guaranteed by an exposure or click. Sessions without clicks and many unclicked impressions are intentional. The report measures actual funnel rates.

Uniform exploration is configured at 30% of requests. For n retrieved candidates and k slots, inclusion probability is k/n and the probability of a specific candidate at a specific displayed position is 1/n. Deterministic popularity traffic has inclusion 1 for chosen items and 0 for unshown candidates, and position probability 1 at its assigned rank. These probabilities are conditional on realized candidates and the recorded policy; they are not full-catalogue retrieval probabilities. Do not divide by zero or certify unsupported target-policy mass.

## Advertising

Eight fictional advertisers and campaigns have integer fixed CPCs, independent bids and finite budgets. The click law is sigmoid(-2.3 + 0.25 user affinity coordinate + 0.15 user-product affinity + 0.2 sin(day/5)) times position^(-0.6). Bernoulli outcomes use separate domain streams. Conditional conversion probability is 0.06, delayed by 0–6 days plus one hour. CPC charges require actual observed clicks; there are no impression charges. Reservation replay prevents overspending or future-outcome leakage. Exposure uses uniform exploration or fixed rotation, without auction or optimization. Budgets can reduce available candidates over time; off-policy analyses must condition on that logged eligibility.

## Fraud and delayed labels

The probability of abstract true fraud is sigmoid(-4.6 + 0.8 hidden risk + 0.25 new_device + 0.12 velocity_1h + 0.35 shifted_period). Hidden risk is normal with mean 0 before test and 0.5 in test, standard deviation 1. Public-feature distributions overlap for normal, legitimate unusual and true-fraud attempts. Persistent devices are selected with probability 0.85; the remainder sample a shared fictional device registry. Device sharing is not itself fraud. True fraud is probabilistic and rare. Authorization probability is 0.94 minus 0.12 times true fraud. No evasion procedure or real payment identifiers exist.

Observed adjudication is a noisy Bernoulli label: positive probability 0.84 for true fraud and 0.008 otherwise. Delay is discrete uniform 2–45 days. Missing future labels remain unavailable. Investigations are abstract review events. Refund/dispute probabilities differ by latent fraud but overlap, and arrive later. They are prohibited at authorization time. The cost fixture uses false negative 50,000 paise, false positive 750 paise and review 200 paise; these are fictional decision inputs, not calibrated commercial losses.

## Moderation

Text uses nine original framing families, benign criticism, benign quoted policy discussion and safe category placeholders. Four independent truth-label proposal rates are 0.09 harassment, 0.08 unsupported safety claim, 0.04 fictional personal-data placeholder and 0.13 spam placeholder. No real personal information, graphic material or detailed threat text is generated. Eighteen percent of examples are ambiguous: annotator label flips occur with probability 0.22 instead of 0.025. Three annotators provide confidence and policy-version metadata. Adjudication is their majority vote; it can differ from truth. Disagreement is the average elementwise vote/majority disagreement.

Family/customer/conversation split isolation prevents direct framing duplicates but does not remove shared vocabulary or explicit label placeholders. Unique note IDs prevent exact duplicates; they do not create linguistic diversity. Do not claim language understanding, policy completeness, fairness, adversarial resilience or realistic moderation robustness from these templates. Corpus term-count fixtures are deliberately small and independent of user text.

## Scope limits

The sample does not simulate a full accounting ledger, learned preferences, identity verification, clinical safety, a real ad auction or actual platform behavior. Transactions are separate alternative scenarios, not incremental sales. Recall denominators cover retrieved judged candidates only. Conditional propensities do not solve unmeasured retrieval bias, interference or cross-scenario attribution. Repeated users, queries, products and templates create dependence. Drift and event rates are illustrative inputs, not calibrated forecasts. Large-scale generation, real-world prediction claims and model implementation remain outside this phase.
