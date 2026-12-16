# Model decision record

Note: luna's price is a workshop price set by the facilitator (0.50 in, 2.50 out per million tokens), between mini and terra; it is not OpenAI's list price. Keep this note with any comparison of the three models.

| Section | Entry |
|---|---|
| Title and date | Day 1 invoice extraction model decision — Prompt Injectors — 2026-12-14 |
| Decision owner | Prompt Injectors team |
| Context (workflow, volume, cost of error) | The system extracts supplier invoice fields into a validated record. It processes 50 benchmark tasks across 3 runs and must prefer safe human escalation over guessed or incorrect financial data. |
| Options considered (three models, routed gateway) | Mini, Luna, Terra, and the routed mini-to-Luna gateway were compared using the same prompt, tasks, and settings. |
| **Decision** | Use the routed mini-to-Luna gateway: start with mini, escalate uncertain or failed work to Luna, and send policy-sensitive or system-failed work to human review. Route invoices above 500 currency units to human review. |
| Evidence (point to the benchmark table) | In results/benchmark_table.md, the routed gateway achieved 100.0% mean accuracy across 3 runs, 100% standard and hard accuracy, 0.0% hallucination, $0.0004 cost per task, $0.0004 cost per correct task, and 4.0% human-review rate. Luna had 100.0% accuracy but $0.000765733 per task; Terra had 100.0% accuracy but $0.0014 per task; Mini had 73.3% mean accuracy and 67% hard-task accuracy. |
| Rejected alternatives and why | Mini was rejected as the primary model because 73.3% mean accuracy and 67% hard-task accuracy are unsafe for financial extraction. Terra was rejected because it matched Luna and routed accuracy but cost $0.0014 per task, above Luna and the routed option. Luna was not selected for every task because the routed gateway achieved equal benchmark accuracy at lower $0.0004 per task. |
| Assumptions (volume, prices, data sensitivity) | The cost worksheet assumes 1,000 tasks and $5.00 as the workshop cost of one person fixing a wrong answer. Luna's price is facilitator-provided workshop pricing; it is not an OpenAI list price. Invoice text is synthetic workshop data and must not contain real customer or personal information. |
| Known limits (what the benchmark did not test) | The benchmark may not represent every real layout, language, currency, provider outage, or future document variation. The $5.00 human-fix cost and 500-currency-unit threshold are workshop assumptions unless approved outside the lab. |
| Rollback conditions (what would make us switch back) | Roll back to Luna for all tasks if routed accuracy falls below the benchmark target, Luna escalation is unavailable, routed latency becomes unacceptable, or human-review volume/cost is materially higher than planned. |
| Caching and local inference (results/caching.md, results/quantization.md) | Stretch exercise, not run today. |
| Review date | 2026-12-21 |
