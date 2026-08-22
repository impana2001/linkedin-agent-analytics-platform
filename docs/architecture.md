# Architecture and design decisions

## Flow
1. Source/API events arrive in the ingestion layer.
2. The ingestion layer reads only events newer than the stored watermark.
3. `source_event_id` is the idempotency key; duplicate events are discarded.
4. Validated records move into the star-schema presentation model.
5. DQ checks score completeness, uniqueness, validity, timeliness and referential integrity.
6. Account-level robust anomaly scores identify unusual acceptance, reply and ghosting behaviour.
7. Power BI consumes facts, dimensions and explicit DAX measures.

## Risk model basis
The model uses median absolute deviation (MAD), a robust statistic that is less sensitive to extreme values than a mean/standard-deviation z-score. A modified robust z-score is calculated for acceptance rate, reply rate and ghost rate and averaged into an anomaly score.

Thresholds used for the prototype:
- `< 1.5`: Low
- `1.5–2.5`: Medium
- `> 2.5`: High

These are operational thresholds for the assessment prototype, not a claim of statistical significance. Production calibration would require substantially more observations and confidence-interval analysis.

## Capacity policy
Recommendations never exceed the account-age tier ceiling from Part 1. Low anomaly retains 100% of the tier invite ceiling, medium reduces it to 75%, and high reduces it to 50%.

## DQ policy
Composite score weights: completeness 25%, uniqueness 20%, validity 25%, timeliness 15%, referential integrity 15%. Prototype pass threshold: 90/100.
