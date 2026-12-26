# Phase 0B data dictionary

Version 0b.1.0. All amounts ending in paise are nonnegative int64 paise. Timestamps are UTC-naive millisecond values. All PKs are single-column, required and unique. Nullable fields carry ?. Foreign keys permit null only when declared nullable. Input roots still require the task feature allowlist.

Availability is defined per table below. A timestamp in a planned horizon is not evidence that the future event occurred. Truth and split metadata must never enter prediction features.

## customers

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| customer_id | string | False |  | Customer id. |
| registration_at | timestamp[ms] | False |  | Registration at. |
| region | string | False |  | Region. |

## products

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| product_id | string | False |  | Product id. |
| category | string | False |  | Category. |
| brand | string | False |  | Brand. |
| name | string | False |  | Name. |
| description | string | False |  | Description. |
| price_paise | int64 | False |  | Retail amount copied exactly from the approved product master. |
| launch_at | timestamp[ms] | False |  | Launch at. |
| retire_at | timestamp[ms] | True |  | Retire at. |
| color | string | False |  | Color. |
| scent | string | False |  | Scent. |
| texture | string | False |  | Texture. |

## channels

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| channel_id | string | False |  | Channel id. |
| channel_type | string | False |  | Channel type. |
| opening_at | timestamp[ms] | False |  | Opening at. |

## content

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| content_id | string | False |  | Content id. |
| product_id | string | False | products | Product id. |
| kind | string | False |  | Kind. |
| title | string | False |  | Title. |
| published_at | timestamp[ms] | False |  | Published at. |

## sessions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| session_id | string | False |  | Session id. |
| customer_id | string | False | customers | Customer id. |
| channel_id | string | False | channels | Channel id. |
| device_class | string | False |  | Device class. |
| started_at | timestamp[ms] | False |  | Started at. |
| surface | string | False |  | Surface. |

## requests

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| request_id | string | False |  | Request id. |
| session_id | string | False | sessions | Session id. |
| requested_at | timestamp[ms] | False |  | Requested at. |
| policy_id | string | False |  | Policy id. |
| exploration_probability | double | False |  | Exploration probability. |
| slots | int64 | False |  | Slots. |

## queries

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| query_id | string | False |  | Query id. |
| request_id | string | False | requests | Request id. |
| query_text | string | False |  | Query text. |
| price_max_paise | int64 | True |  | Price max paise. Integer paise. |
| category_filter | string | True |  | Category filter. |
| reformulates_query_id | string | True | queries | Reformulates query id. |

## candidates

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| candidate_id | string | False |  | Candidate id. |
| request_id | string | False | requests | Request id. |
| product_id | string | False | products | Product id. |
| content_id | string | True | content | Content id. |
| inclusion_probability | double | False |  | Probability candidate is shown at any position, conditional on candidate set and policy; zero is valid for unsupported deterministic candidates. |

## exposures

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| impression_id | string | False |  | Impression id. |
| candidate_id | string | False | candidates | Candidate id. |
| request_id | string | False | requests | Request id. |
| shown_at | timestamp[ms] | False |  | Shown at. |
| position | int64 | False |  | Position. |
| assignment_probability | double | False |  | Probability for this specific candidate at this shown position, conditional on the logged eligible candidate set and policy. |

## actions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| action_id | string | False |  | Action id. |
| impression_id | string | False | exposures | Impression id. |
| action_type | string | False |  | Action type. |
| occurred_at | timestamp[ms] | False |  | Occurred at. |
| dwell_seconds | int64 | True |  | Dwell seconds. |

## exposure_outcomes

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| impression_id | string | False | exposures | Impression id. |
| click_label | int64 | True |  | Click label. |
| purchase_label | int64 | True |  | Purchase label. |
| click_window_end | timestamp[ms] | False |  | Click window end. |
| purchase_window_end | timestamp[ms] | False |  | Purchase window end. |
| click_censored | bool | False |  | Click censored. |
| purchase_censored | bool | False |  | Purchase censored. |
| available_at | timestamp[ms] | False |  | Time this observation or mature outcome is available; incomplete labels stay null. Status rows use the observation cutoff for incomplete windows. |

## session_outcomes

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| session_id | string | False | sessions | Session id. |
| abandoned | bool | True |  | Abandoned. |
| observed_clicks | int64 | False |  | Observed clicks. |
| session_censored | bool | False |  | Session censored. |
| available_at | timestamp[ms] | False |  | Time this observation or mature outcome is available; incomplete labels stay null. Status rows use the observation cutoff for incomplete windows. |

## transactions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| transaction_id | string | False |  | Transaction id. |
| customer_id | string | False | customers | Customer id. |
| product_id | string | False | products | Product id. |
| occurred_at | timestamp[ms] | False |  | Occurred at. |
| amount_paise | int64 | False |  | Amount paise. Integer paise. |
| source | string | False |  | Source. |
| scenario_namespace | string | False |  | Alternative simulated commerce; not a baseline order ledger. |

## conversions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| conversion_id | string | False |  | Conversion id. |
| impression_id | string | False | exposures | Impression id. |
| cart_action_id | string | False | actions | Cart action id. |
| transaction_id | string | False | transactions | Transaction id. |
| converted_at | timestamp[ms] | False |  | Converted at. |

## advertisers

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| advertiser_id | string | False |  | Advertiser id. |
| fictional_name | string | False |  | Fictional name. |

## ad_campaigns

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_campaign_id | string | False |  | Ad campaign id. |
| advertiser_id | string | False | advertisers | Advertiser id. |
| start_at | timestamp[ms] | False |  | Start at. |
| end_at | timestamp[ms] | False |  | End at. |
| budget_paise | int64 | False |  | Budget paise. Integer paise. |
| billing_model | string | False |  | Billing model. |

## ads

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_id | string | False |  | Ad id. |
| ad_campaign_id | string | False | ad_campaigns | Ad campaign id. |
| product_id | string | False | products | Product id. |
| creative | string | False |  | Creative. |
| bid_paise | int64 | False |  | Bid paise. Integer paise. |
| cpc_paise | int64 | False |  | Cpc paise. Integer paise. |

## ad_requests

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_request_id | string | False |  | Ad request id. |
| session_id | string | False | sessions | Session id. |
| requested_at | timestamp[ms] | False |  | Requested at. |
| placement | string | False |  | Placement. |
| policy_id | string | False |  | Policy id. |

## ad_candidates

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_candidate_id | string | False |  | Ad candidate id. |
| ad_request_id | string | False | ad_requests | Ad request id. |
| ad_id | string | False | ads | Ad id. |
| inclusion_probability | double | False |  | Probability candidate is shown at any position, conditional on candidate set and policy; zero is valid for unsupported deterministic candidates. |
| remaining_budget_paise | int64 | False |  | Request-time budget less charged costs and outstanding one-CPC reservations; no future click knowledge. |

## ad_impressions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_impression_id | string | False |  | Ad impression id. |
| ad_candidate_id | string | False | ad_candidates | Ad candidate id. |
| shown_at | timestamp[ms] | False |  | Shown at. |
| position | int64 | False |  | Position. |
| assignment_probability | double | False |  | Probability for this specific candidate at this shown position, conditional on the logged eligible candidate set and policy. |

## ad_clicks

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_click_id | string | False |  | Ad click id. |
| ad_impression_id | string | False | ad_impressions | Ad impression id. |
| clicked_at | timestamp[ms] | False |  | Clicked at. |

## ad_costs

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| cost_id | string | False |  | Cost id. |
| ad_click_id | string | False | ad_clicks | Ad click id. |
| ad_campaign_id | string | False | ad_campaigns | Ad campaign id. |
| charged_at | timestamp[ms] | False |  | Charged at. |
| amount_paise | int64 | False |  | Amount paise. Integer paise. |

## ad_conversions

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_conversion_id | string | False |  | Ad conversion id. |
| ad_click_id | string | False | ad_clicks | Ad click id. |
| transaction_id | string | False | transactions | Transaction id. |
| converted_at | timestamp[ms] | False |  | Converted at. |

## ad_outcomes

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_impression_id | string | False | ad_impressions | Ad impression id. |
| click_label | int64 | True |  | Click label. |
| conversion_label | int64 | True |  | Conversion label. |
| click_window_end | timestamp[ms] | False |  | Click window end. |
| attribution_end | timestamp[ms] | False |  | Attribution end. |
| click_censored | bool | False |  | Click censored. |
| conversion_censored | bool | False |  | Conversion censored. |
| available_at | timestamp[ms] | False |  | Time this observation or mature outcome is available; incomplete labels stay null. Status rows use the observation cutoff for incomplete windows. |

## devices

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| device_id | string | False |  | Device id. |
| device_class | string | False |  | Device class. |
| created_at | timestamp[ms] | False |  | Created at. |

## account_devices

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| link_id | string | False |  | Link id. |
| customer_id | string | False | customers | Customer id. |
| device_id | string | False | devices | Device id. |
| linked_at | timestamp[ms] | False |  | Linked at. |

## authorizations

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| attempt_id | string | False |  | Attempt id. |
| customer_id | string | False | customers | Customer id. |
| device_id | string | False | devices | Device id. |
| product_id | string | False | products | Product id. |
| attempted_at | timestamp[ms] | False |  | Attempted at. |
| amount_paise | int64 | False |  | Amount paise. Integer paise. |
| velocity_1h | int64 | False |  | Count of earlier authorizations by the same customer in the previous inclusive hour. |
| new_device | bool | False |  | True for the first observed customer-device pair at this attempt; later pairs are false. |
| authorized | bool | False |  | Authorized. |
| transaction_id | string | True | transactions | Transaction id. |

## investigations

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| investigation_id | string | False |  | Investigation id. |
| attempt_id | string | False | authorizations | Attempt id. |
| opened_at | timestamp[ms] | False |  | Opened at. |
| reason | string | False |  | Reason. |

## adjudications

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| adjudication_id | string | False |  | Adjudication id. |
| attempt_id | string | False | authorizations | Attempt id. |
| adjudicated_at | timestamp[ms] | False |  | Adjudicated at. |
| confirmed_label | int64 | False |  | Confirmed label. |
| confidence | double | False |  | Confidence. |
| policy_version | string | False |  | Policy version. |

## fraud_label_status

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| attempt_id | string | False | authorizations | Attempt id. |
| label_window_end | timestamp[ms] | False |  | Label window end. |
| label_censored | bool | False |  | Label censored. |
| available_at | timestamp[ms] | False |  | Time this observation or mature outcome is available; incomplete labels stay null. Status rows use the observation cutoff for incomplete windows. |

## refunds

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| refund_id | string | False |  | Refund id. |
| attempt_id | string | False | authorizations | Attempt id. |
| transaction_id | string | False | transactions | Transaction id. |
| refunded_at | timestamp[ms] | False |  | Refunded at. |
| amount_paise | int64 | False |  | Amount paise. Integer paise. |

## disputes

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| dispute_id | string | False |  | Dispute id. |
| attempt_id | string | False | authorizations | Attempt id. |
| transaction_id | string | False | transactions | Transaction id. |
| filed_at | timestamp[ms] | False |  | Filed at. |
| category | string | False |  | Category. |

## posts

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| post_id | string | False |  | Post id. |
| customer_id | string | False | customers | Customer id. |
| conversation_id | string | False |  | Conversation id. |
| product_id | string | False | products | Product id. |
| created_at | timestamp[ms] | False |  | Created at. |
| content_type | string | False |  | Content type. |
| text | string | False |  | Text. |

## annotations

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| annotation_id | string | False |  | Annotation id. |
| post_id | string | False | posts | Post id. |
| annotator_id | string | False |  | Annotator id. |
| annotated_at | timestamp[ms] | False |  | Annotated at. |
| harassment | int64 | False |  | Harassment. |
| unsafe_claim | int64 | False |  | Unsafe claim. |
| personal_data | int64 | False |  | Personal data. |
| spam | int64 | False |  | Spam. |
| confidence | double | False |  | Confidence. |
| policy_version | string | False |  | Policy version. |

## moderation_adjudications

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| post_id | string | False | posts | Post id. |
| adjudicated_at | timestamp[ms] | False |  | Adjudicated at. |
| harassment | int64 | False |  | Harassment. |
| unsafe_claim | int64 | False |  | Unsafe claim. |
| personal_data | int64 | False |  | Personal data. |
| spam | int64 | False |  | Spam. |
| disagreement | double | False |  | Mean annotator-majority disagreement across three votes and four labels. |
| policy_version | string | False |  | Policy version. |

## moderation_status

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| post_id | string | False | posts | Post id. |
| label_window_end | timestamp[ms] | False |  | Label window end. |
| label_censored | bool | False |  | Label censored. |
| available_at | timestamp[ms] | False |  | Time this observation or mature outcome is available; incomplete labels stay null. Status rows use the observation cutoff for incomplete windows. |

## split_membership

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| entity_id | string | False |  | Entity id. |
| entity_kind | string | False |  | Entity kind. |
| partition | string | False |  | Partition. |
| group_id | string | False |  | Group id. |
| cold_start | bool | False |  | No extension discovery history before test; baseline accounts may be established. |

## user_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| customer_id | string | False | customers | Customer id. |
| affinity_0 | double | False |  | Affinity 0. |
| affinity_1 | double | False |  | Affinity 1. |
| affinity_2 | double | False |  | Affinity 2. |
| drift_0 | double | False |  | Drift 0. |
| drift_1 | double | False |  | Drift 1. |
| drift_2 | double | False |  | Drift 2. |

## product_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| product_id | string | False | products | Product id. |
| vector_0 | double | False |  | Vector 0. |
| vector_1 | double | False |  | Vector 1. |
| vector_2 | double | False |  | Vector 2. |
| popularity_weight | double | False |  | Popularity weight. |

## candidate_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| candidate_id | string | False | candidates | Candidate id. |
| relevance_grade | int64 | False |  | Truth-only ordinal judgment 0–3, independent of displayed rank. |
| affinity | double | False |  | Affinity. |
| temporal_preference | double | False |  | Temporal preference. |
| price_effect | double | False |  | Price effect. |
| seasonality | double | False |  | Seasonality. |
| channel_effect | double | False |  | Channel effect. |
| freshness | double | False |  | Freshness. |

## exposure_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| impression_id | string | False | exposures | Impression id. |
| structural_click_probability | double | False |  | Structural click probability. |
| position_multiplier | double | False |  | Position multiplier. |
| uniform_draw | double | False |  | Uniform draw. |
| potential_click | int64 | False |  | Truth-only Bernoulli outcome under exposure, not a feature or an unseen negative. |
| potential_purchase | int64 | False |  | Potential purchase. |
| potential_click_at | timestamp[ms] | True |  | Potential click at. |
| potential_purchase_at | timestamp[ms] | True |  | Potential purchase at. |

## ad_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| ad_candidate_id | string | False | ad_candidates | Ad candidate id. |
| structural_click_probability | double | False |  | Structural click probability. |
| uniform_draw | double | False |  | Uniform draw. |
| potential_click | int64 | False |  | Truth-only Bernoulli outcome under exposure, not a feature or an unseen negative. |
| potential_conversion | int64 | False |  | Potential conversion. |

## fraud_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| attempt_id | string | False | authorizations | Attempt id. |
| fraud_probability | double | False |  | Fraud probability. |
| true_fraud | int64 | False |  | True fraud. |
| population | string | False |  | Population. |
| label_delay_days | int64 | False |  | Label delay days. |
| detection_probability | double | False |  | Detection probability. |

## moderation_truth

Root: {section(name)}. PK: {KEYS[name]}. Available: {availability}.

| Field | Type | Null | FK | Meaning |
|---|---|---|---|---|
| post_id | string | False | posts | Post id. |
| template_family | string | False |  | Template family. |
| harassment | int64 | False |  | Harassment. |
| unsafe_claim | int64 | False |  | Unsafe claim. |
| personal_data | int64 | False |  | Personal data. |
| spam | int64 | False |  | Spam. |
| ambiguous | bool | False |  | Ambiguous. |
