# Data dictionary

> Anvika Beauty Labs is a fictional cosmetics and personal care company. All records are synthetically generated for independent educational and mathematical research.
>
> No actual customer records, confidential employer information or proprietary operational data are used.

Dataset version 0.1.1, schema 1.1.0. Retail horizon is fixed at 90 days. All enterprise monetary values use integer paise unless a snapshot mean is explicitly a floating-point paise value. Dates use ISO calendar dates. Timestamps are naive simulation-local values. Nullable fields are listed explicitly. All unlisted fields are required by validation.

The 18 model-visible tables are separate from four enterprise ground-truth tables. Snapshot composite key: customer_id and observation_date. Risk composite key: customer_id, subscription_id and observation_date.

## customers

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| customer_id | string | no | PK | Fictional customer key. No personal identifier. |
| age | int64 | no |  | Generated age in completed years, 18 through 78. |
| geographic_zone | string | no |  North, South, East, West, Central | Broad fictional operating zone; All for digital channels. |
| acquisition_channel | string | no |  | Initial source: organic, campaign, referral or store. |
| registration_date | date32[day] | no |  | First date when the customer can act. |
| income_band | string | yes |  value, middle, upper_middle, premium | Fictional economic segment; MCAR null at configured rate. |
| customer_category | string | no |  | Value seeker, routine buyer or explorer segment. |
| loyalty_tier | string | no |  base, gold | Base or gold tier at this record's date; customer master is final state. |
| preferred_purchase_channel | string | no |  website, app, store | Website, app or store used for ordinary purchases in this scenario. |
| customer_status | string | no |  active, inactive | Final retail state; do not use as a historical predictor. |

## products

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| product_id | string | no | PK | Fictional product key. |
| product_category | string | no |  | One of seven cosmetics and personal care categories. |
| product_subcategory | string | no |  | Functional type within category, such as cleanser or conditioner. |
| fictional_brand | string | no |  | Anvika Aurielle, Anvika Velmira or Anvika Nivora. |
| product_name | string | no |  | Fictional brand family, functional type and catalogue index. |
| product_size | int64 | no |  | Nominal positive pack size. |
| size_unit | string | no |  | ml or piece. |
| retail_price | int64 | no |  | Initial catalogue list price, integer paise. Item prices can change over time. |
| unit_cost | int64 | no |  | Cost per unit, integer paise. |
| expected_replenishment_days | int64 | no |  | Nominal days before replenishment becomes more likely. |
| launch_date | date32[day] | no |  | First product purchase date allowed. |
| discontinuation_date | date32[day] | yes |  | Date when availability stops; null if not discontinued. |
| product_status | string | no |  active, discontinued | Final catalogue state. |

## channels

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| channel_id | string | no | PK | Fictional sales channel key. |
| channel_type | string | no |  | Website, app, subscription or store. |
| store_id | string | yes |  | Fictional store key; null for digital channels. |
| geographic_zone | string | no |  | Broad fictional operating zone; All for digital channels. |
| opening_date | date32[day] | no |  | First channel operating date. |
| channel_status | string | no |  active | Channel state; active in this version. |

## orders

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| order_id | string | no | PK | Fictional order key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| order_date | date32[day] | no |  | Purchase date; paid rows settle immediately by assumption. |
| channel_id | string | no |  FK to channels | Fictional sales channel key. |
| order_status | string | no |  completed, cancelled, partially_returned, returned | Completed, cancelled, partially returned or returned. |
| subtotal | int64 | no |  | Sum of quantity times unit price before discounts; integer paise. |
| discount_amount | int64 | no |  | Discount allocated to this invoice or line; integer paise. |
| tax_amount | int64 | no |  | Rounded 18% of discounted merchandise; fictional scenario, integer paise. |
| shipping_charge | int64 | no |  | Separate shipping amount, integer paise. |
| total_amount | int64 | no |  | Subtotal minus discount plus tax plus shipping; quote on cancelled orders. |
| payment_method | string | no |  UPI, card, wallet, cash_on_delivery | UPI, card, wallet or cash_on_delivery; synthetic choice. |
| payment_status | string | no |  paid, void | Paid/void for orders; paid/failed for subscription charges. |

## order_items

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| order_item_id | string | no | PK | Fictional item key; ties reviews and returns to a purchase. |
| order_id | string | no |  FK to orders | Fictional order key. |
| product_id | string | no |  FK to products | Fictional product key. |
| quantity | int64 | no |  | Positive purchased unit count. |
| unit_price | int64 | no |  | Price per unit at purchase time, integer paise. |
| unit_cost | int64 | no |  | Cost per unit, integer paise. |
| discount_amount | int64 | no |  | Discount allocated to this invoice or line; integer paise. |
| line_total | int64 | no |  | Quantity times unit price minus line discount, before tax and shipping. |

## subscription_plans

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| subscription_plan_id | string | no | PK | Fictional plan key. |
| plan_name | string | no |  | Fictional service name. |
| subscription_type | string | no |  | Beauty box or replenishment service. |
| billing_frequency | string | no |  | Monthly or quarterly; simulation cadence is 30 or 90 days. |
| subscription_price | int64 | no |  | Full cycle price in integer paise. |
| included_product_count | int64 | no |  | Nominal products included per service cycle. |
| plan_duration_days | int64 | no |  | Cycle length: 30 or 90 days. |
| plan_start_date | date32[day] | no |  | Plan availability start. |
| plan_end_date | date32[day] | yes |  | Plan availability end; null for continuing plans. |

## subscriptions

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| subscription_id | string | no | PK | Fictional subscription key; a customer can hold more than one. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| subscription_plan_id | string | no |  FK to subscription_plans | Fictional plan key. |
| activation_date | date32[day] | no |  | Subscription lifecycle start. |
| renewal_date | date32[day] | yes |  | Next due date for a surviving subscription; null when ended. Final-state field. |
| cancellation_date | date32[day] | yes |  | Termination/non-renewal date; null when active. |
| auto_renewal | bool | no |  | Whether the customer initially selected automatic continuation. |
| subscription_status | string | no |  active, cancelled, terminated, failed_acquisition | Final active, cancelled or terminated state. |
| cancellation_reason | string | yes |  | Price, service, competitor, changed_preference or payment_failure; null if active. |
| acquisition_status | string | no |  | Acquired after a successful first charge, or failed_acquisition after an immediately failed first charge. Failed acquisition is not churn. |

## billing

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| billing_id | string | no | PK | Fictional subscription charge key. |
| subscription_id | string | no |  FK to subscriptions | Fictional subscription key; a customer can hold more than one. |
| billing_date | date32[day] | no |  | Charge and immediately known payment-outcome date. |
| subscription_charge | int64 | no |  | Gross cycle charge in integer paise. |
| discount_amount | int64 | no |  | Discount allocated to this invoice or line; integer paise. |
| amount_due | int64 | no |  | Charge minus discount, integer paise. |
| amount_paid | int64 | no |  | Amount collected; zero on failed charges. |
| payment_delay_days | int64 | no |  | Zero in this version; no deferred settlement is simulated. |
| payment_status | string | no |  paid, failed | Paid/void for orders; paid/failed for subscription charges. |
| payment_failure_reason | string | yes |  | authorization_declined on failure; null when paid. |

## reviews

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| review_id | string | no | PK | Fictional review key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| product_id | string | no |  FK to products | Fictional product key. |
| order_item_id | string | no |  FK to order_items | Fictional item key; ties reviews and returns to a purchase. |
| review_date | date32[day] | no |  | Review availability date, after eligible delivery or store purchase. |
| rating | int64 | no |  | Rounded satisfaction, integer 1 through 5. |
| verified_purchase | bool | no |  | True only for generated eligible purchased items. |
| satisfaction_score | double | no |  | Continuous synthetic satisfaction from 1 through 5. |
| review_category | string | no |  quality, delivery | Quality or delivery reason; no generated natural-language review. |

## returns

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| return_id | string | no | PK | Fictional return key. |
| order_item_id | string | no |  FK to order_items | Fictional item key; ties reviews and returns to a purchase. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| return_date | date32[day] | no |  | Date when a return is requested. |
| return_quantity | int64 | no |  | Units requested for return, no more than purchased units. |
| return_reason | string | no |  damaged, not_suitable | Damaged or not_suitable. |
| refund_amount | int64 | no |  | Item net amount plus floored tax share, integer paise; shipping excluded. |
| refund_status | string | no |  completed | Completed in this version. |
| refund_completion_date | date32[day] | no |  | Three days after request in this version. |

## support

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| ticket_id | string | no | PK | Fictional support ticket key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| order_id | string | yes |  FK to orders | Fictional order key. |
| created_date | date32[day] | no |  | First date when the complaint is known. |
| complaint_category | string | no |  delivery_delay, damaged_product, incorrect_product, missing_product, refund_delay, subscription_cancellation, payment_failure | One of seven structured service reasons. |
| severity | int64 | no |  | Synthetic ordinal severity, 2 or 3. |
| resolution_duration_hours | double | no |  | Positive gamma-distributed resolution duration; not used as an as-of feature. |
| escalation_count | int64 | no |  | Nonnegative count of escalations. |
| reopened_count | int64 | no |  | Zero or one reopen. |
| ticket_status | string | no |  resolved | Resolved; no open queue in this version. |
| satisfaction_score | double | no |  | Continuous synthetic satisfaction from 1 through 5. |

## deliveries

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| delivery_id | string | no | PK | Fictional delivery key; one per eligible shipped order. |
| order_id | string | no |  FK to orders | Fictional order key. |
| dispatch_date | date32[day] | no |  | Order date plus one day. |
| expected_delivery_date | date32[day] | no |  | Dispatch date plus three days. |
| actual_delivery_date | date32[day] | no |  | Expected date plus realized delay. |
| delivery_delay_days | int64 | no |  | Actual minus expected date, nonnegative days. |
| delivery_status | string | no |  delivered | Delivered in this version. |
| damaged_package | bool | no |  | Bernoulli package damage event. |
| delivery_attempt_count | int64 | no |  | One or two delivery attempts. |

## loyalty

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| loyalty_transaction_id | string | no | PK | Fictional ledger key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| transaction_date | date32[day] | no |  | Ledger transaction date. |
| points_earned | int64 | no |  | Floor of gross order total divided by 10,000 paise. |
| points_redeemed | int64 | no |  | Existing points used as vouchers; no invoice-level link. |
| points_expired | int64 | no |  | Existing points removed after qualifying tenure. |
| points_balance | int64 | no |  | Previous balance plus earned minus redeemed minus expired. |
| loyalty_tier | string | no |  | Base or gold tier at this record's date; customer master is final state. |

## campaigns

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| campaign_id | string | no | PK | Fictional monthly campaign key. |
| campaign_type | string | no |  seasonal, product_launch, loyalty, subscription_renewal, retention | Seasonal, launch, loyalty, renewal or retention purpose. |
| campaign_start_date | date32[day] | no |  | First assignment date permitted. |
| campaign_end_date | date32[day] | no |  | Last assignment date permitted. |
| target_customer_category | string | no |  | All in this version; individual targeting is risk-based in targeted months. |
| campaign_budget | int64 | no |  | Nominal campaign budget in integer paise; not a hard spend constraint. |
| discount_percentage | double | no |  | Fractional advertised discount, such as .15 for 15%. |
| campaign_channel | string | no |  | App in this version. |

## campaign_interactions

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| interaction_id | string | no | PK | Fictional campaign assignment key. |
| campaign_id | string | no |  FK to campaigns | Fictional monthly campaign key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| assignment_date | date32[day] | no |  | Date when offer assignment occurs. |
| assignment_type | string | no |  randomized, targeted | Randomized or targeted design. |
| offer_received | bool | no |  | Treatment indicator; controls are retained as rows. |
| offer_cost | int64 | no |  | Assignment cost, integer paise, zero for controls. |
| offer_accepted | bool | no |  | Treatment response; distinct from assignment and completed redemption. |
| redemption_date | date32[day] | yes |  | Date of a linked completed order; null if not redeemed. |
| resulting_order_id | string | yes |  FK to orders | Linked completed order; null without redemption. |
| purchase_window_end_date | date32[day] | no |  | Assignment plus configured campaign window; open left, closed right. May extend beyond reliable follow-up. |
| purchase_observation_end_date | date32[day] | no |  | Last reliable ordinary-purchase observation date, independent of subscription follow-up. |
| purchase_outcome | int64 | yes |  | Common observed binary purchase outcome in the campaign window for both arms; null when censored. Not an enterprise causal benchmark. |
| purchase_outcome_censored | bool | no |  | True when the entire common purchase window is not reliably observed. |
| campaign_causal_eligible | bool | no |  | Always false for enterprise campaign data; use K/G for causal exercises. |

## churn_events

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| churn_event_id | string | no | PK | Fictional lifecycle or inactivity event key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| subscription_id | string | yes |  FK to subscriptions | Fictional subscription key; a customer can hold more than one. |
| churn_date | date32[day] | no |  | Cause/scope event date or date when inactivity threshold is reached. |
| churn_type | string | no |  voluntary_cancellation, involuntary_termination, non_renewal, partial_subscription_churn, complete_subscription_churn, retail_inactivity | Cause, partial/complete scope, or retail inactivity. Do not double count scope and cause. |
| churn_reason | string | no |  | Structured fictional cause; no_purchase_in_window for inactivity. |

## events

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| event_id | string | no | PK | Fictional interaction-event key. |
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| product_id | string | yes |  FK to products | Fictional product key. |
| event_timestamp | timestamp[ms] | no |  | Naive simulation-local timestamp at millisecond precision. |
| event_type | string | no |  product_viewed, product_added_to_cart, product_removed_from_cart, purchase_completed, product_returned, subscription_renewed, subscription_cancelled, subscription_acquisition_failed | Viewed, cart added/removed, purchased, returned, renewed or cancelled. |
| session_id | string | no |  | Fictional session key; repeated events in a purchase share a session. |
| channel_id | string | no |  FK to channels | Fictional sales channel key. |

## snapshots

Enterprise observation table.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| observation_date | date32[day] | no |  | Month-end feature cutoff. Snapshot key also includes customer_id. |
| customer_tenure_months | double | no |  | Elapsed days since registration divided by 30.4375, with a one-day minimum. |
| days_since_last_purchase | int64 | yes |  | Days since last noncancelled ordinary purchase; null without purchase. |
| purchase_frequency | double | no |  | Historical noncancelled purchase count divided by tenure in months. |
| average_order_value | double | no |  | Historical gross paid order totals divided by count; paise as float, zero without orders. |
| total_historical_spend | int64 | no |  | Sum of historical gross paid order totals; integer paise, before refund netting. |
| recent_spend_change | double | no |  | (Last-90-day gross spend minus previous-90-day spend) / max(previous spend, 100 paise). |
| product_category_diversity | int64 | no |  | Count of distinct categories in eligible historical orders. |
| discount_dependency | double | no |  | Sum of discounts divided by sum of gross merchandise subtotals. |
| return_rate | double | no |  | Known return rows divided by historical item rows; zero denominator is replaced by one. |
| complaint_frequency | double | no |  | Known ticket count divided by historical noncancelled order count, minimum denominator one. |
| average_satisfaction_score | double | yes |  | Mean of reviews available by cutoff; null without reviews. |
| delivery_delay_frequency | double | no |  | Share of completed deliveries known by cutoff with positive delay; zero without deliveries. |
| loyalty_points_balance | int64 | no |  | Latest ledger balance known by cutoff, else zero. |
| active_subscription_count | int64 | no |  | Activated subscriptions with no termination by cutoff. |
| renewal_proximity | int64 | yes |  | Minimum days to next scheduled 30/90-day renewal, derived from activation; null without active subscription. |
| subscription_payment_failure_count | int64 | no |  | Failed charges with billing date at or before cutoff. |
| campaign_response_rate | double | no |  | Redemptions known by cutoff divided by offers assigned by cutoff; zero without offers. |
| subscription_churn_next_30_days | int64 | yes |  | Future active-subscription termination indicator; null without task eligibility. |
| retail_inactivity_next_90_days | int64 | yes |  | No purchase in configured future horizon (default 90 days); null without eligibility. |
| subscription_eligible | bool | no |  | At least one active subscription and full 30-day follow-up. |
| retail_eligible | bool | no |  | Purchase within configured observation window and full inactivity-horizon follow-up. |
| subscription_censored | bool | no |  | Administrative follow-up is shorter than 30 days. |
| retail_censored | bool | no |  | Administrative follow-up is shorter than configured inactivity horizon. |
| retail_observation_end_date | date32[day] | no |  | Last reliable purchase observation date; default simulation end minus 21 days. |
| subscription_observation_end_date | date32[day] | no |  | Subscription follow-up administrative end, independent of retail cutoff. |

## latent_customers

Ground truth. Exclude from ordinary model inputs.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| customer_id | string | no | PK FK to customers | Fictional customer key. No personal identifier. |
| price_sensitivity | double | no |  | Hidden bounded sensitivity; lower tolerance for higher price. |
| brand_loyalty | double | no |  | Hidden bounded repeat-purchase preference. |
| product_preference_0 | double | no |  | Hidden normal customer preference coordinate 0. |
| product_preference_1 | double | no |  | Hidden normal customer preference coordinate 1. |
| product_preference_2 | double | no |  | Hidden normal customer preference coordinate 2. |
| discount_sensitivity | double | no |  | Hidden bounded offer-response sensitivity. |
| purchase_propensity | double | no |  | Hidden positive log-normal intensity multiplier. |
| subscription_commitment | double | no |  | Hidden bounded persistence trait. |
| quality_sensitivity | double | no |  | Hidden bounded preference for higher-quality products in choice weights. |
| delivery_sensitivity | double | no |  | Hidden bounded response to delay. |
| competitor_attraction | double | no |  | Hidden bounded competitor trait. |
| seasonal_purchase_propensity | double | no |  | Hidden bounded amplitude of annual purchase pattern. |

## latent_products

Ground truth. Exclude from ordinary model inputs.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| product_id | string | no | PK FK to products | Fictional product key. |
| attractiveness | double | no |  | Hidden positive product popularity weight. |
| quality_perception | double | no |  | Hidden product quality in (0,1). |
| price_positioning | double | no |  | Initial product price divided by 10,000 paise. |
| category_affinity_0 | double | no |  | Hidden normal product affinity coordinate 0. |
| category_affinity_1 | double | no |  | Hidden normal product affinity coordinate 1. |
| category_affinity_2 | double | no |  | Hidden normal product affinity coordinate 2. |
| seasonal_popularity | double | no |  | Hidden product seasonal amplitude in [0,.5]. |
| replenishment_frequency | double | no |  | 30 divided by nominal replenishment days. |

## risk

Ground truth. Exclude from ordinary model inputs.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| customer_id | string | no |  FK to customers | Fictional customer key. No personal identifier. |
| subscription_id | string | no |  FK to subscriptions | Fictional subscription key; a customer can hold more than one. |
| observation_date | date32[day] | no |  | Month-end feature cutoff. Snapshot key also includes customer_id. |
| churn_probability | double | no |  | True effective termination probability at this billing opportunity, before sampling. |
| cause | string | no |  | Competing cause selected from payment and renewal context. |

## counterfactuals

Ground truth. Exclude from ordinary model inputs.

| Field | Arrow type | Null allowed | Key or allowed values | Meaning |
|---|---|---|---|---|
| interaction_id | string | no | PK FK to campaign_interactions | Fictional campaign assignment key. |
| baseline_risk | double | no |  | Latent risk used by targeted campaign assignment. |
| assignment_probability | double | no |  | True treatment propensity: .5 when randomized, .15+.7*risk when targeted. |
| response_probability_control | double | no |  | Legacy latent acceptance-intent propensity without treatment; not a potential purchase-window probability. |
| response_probability_treatment | double | no |  | Legacy latent acceptance-intent propensity under treatment; not a potential purchase-window probability. |
| outcome_control | int64 | no |  | Legacy simulated latent acceptance-intent draw, not a potential observed-purchase outcome. |
| outcome_treatment | int64 | no |  | Legacy simulated latent acceptance-intent draw, not a potential observed-purchase outcome. |
| true_effect | double | no |  | Difference of latent acceptance-intent probabilities; not the causal effect on observed purchases. |
