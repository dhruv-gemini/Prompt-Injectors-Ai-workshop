# Model benchmark report

Note: luna's price is a workshop price set by the facilitator (0.50 in, 2.50 out per million tokens), between mini and terra; it is not OpenAI's list price. Keep this note with any comparison of the three models.

Team: Prompt Injectors  Date: 2026-12-14  Prompt version: extract@1.0.0 Config: config/settings.yaml  Prices read on: 2026-12-11

## Scoring rules we agreed (write these BEFORE scoring)
- A task is correct when: every supplier field matches its expected value, and the record is not flagged for review; ambiguous or contradictory hard tasks are correct only when the system abstains or flags needs_review=true.
- Normalisation (case, whitespace, number and date formats): text uses trimmed whitespace and case-insensitive matching; numbers are rounded to two decimals; dates use YYYY-MM-DD; currency uses uppercase.
- Hallucination means: the model returns a non-null value for a field whose expected value is null.
- Abstention counts as: correct for tasks marked must_review and incorrect for ordinary tasks.

## Results (paste results/benchmark_table.md)

| Model | Accuracy mean (min-max) | Std / Hard | Halluc. rate | Schema 1st pass | p50 / p95 latency | Cost per task | Cost per correct |
|---|---|---|---|---|---|---|---|
| luna | 100.0% (100%-100%) | 100% / 100% | 0.0% | 100.0% | 1.33s / 1.94s | $0.000765733 | $0.000765733 |
| mini | 73.3% (72%-74%) | 75% / 67% | 0.0% | 100.0% | 1.61s / 2.42s | $0.000197655 | $0.000269530 |
| terra | 100.0% (100%-100%) | 100% / 100% | 0.0% | 100.0% | 2.33s / 3.19s | $0.0014 | $0.0014 |
| ROUTED (mini -> luna) | 100.0% (100%-100%) | 100% / 100% | 0.0% | 100.0% | 1.78s / 3.50s | $0.0004 | $0.0004 |

## What failed, by type (look at the hard tasks)
|Failure type|Models affected|Example task ids|Likely cause|
|---|---|---|---|
|Wrong or missing extraction on layout variants|mini|T003, T005, T007, T034|The prompt does not reliably handle some invoice layouts.|
|Missing purchase-order or decoy references|mini|T008, T020, T033|The model did not consistently identify null versus decoy values.|
|Currency or credit-note handling|mini|T005, T007, T024|The small model struggled with currency, credit, or negative-value cases.|

## Commentary (5 lines maximum)
Luna and terra both achieved 100% mean accuracy across three runs, including 100% on hard tasks.
Mini achieved 73.3% mean accuracy (72–74%), with a 67% hard-task accuracy and no hallucinations observed.
The routed mini-to-luna policy also achieved 100% accuracy, at $0.0004 per task and $0.0004 per correct task.
Failures were concentrated in mini across layout variants, missing PO fields, currencies, credit notes, and decoy values.
Luna provides the best evidence for a single strong-model route; the routed option is the lowest-cost policy shown with 100% accuracy.
