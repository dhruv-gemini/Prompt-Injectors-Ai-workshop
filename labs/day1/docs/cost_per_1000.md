# Cost per 1,000 tasks

Cost per task = (input tokens x input price + output tokens x output price) x attempts
Cost per correct task = cost per task / accuracy
Cost per 1,000 tasks = cost per task x 1,000

Note: luna's price (0.50 in, 2.50 out per million tokens) is a workshop price set by the facilitator, between mini and terra, not OpenAI's list price. Keep this note with any figure that compares the three models.

Prices read from the provider price pages on: 2026-12-11

| | luna | terra | mini | Routed (mini -> luna) |
|---|---|---|---|---|
| Avg input tokens per task | 914 | 914 | 914 | 1201 |
| Avg output tokens per task | 124 | 96 | 101 | 141 |
| Avg attempts per task (incl. repair) | 1.00 | 1.00 | 1.00 | 1.31 |
| Cost per task | $0.000765733 | $0.0014 | $0.000197655 | $0.0004 |
| Accuracy | 100.0% | 100.0% | 73.3% | 100.0% |
| Cost per correct task | $0.000765733 | $0.0014 | $0.000269530 | $0.0004 |
| Plus: cost of a person fixing a wrong answer (agreed with product lead) | $0.00 | $0.00 | $1,333.33 | $0.00 |
| **Cost per 1,000 tasks** | **$0.77** | **$1.40** | **$1,333.53** | **$0.44** |

Assumptions: 1,000-task volume; benchmark accuracy from three runs of 50 real benchmark tasks; model-only costs use the configured prices and benchmark token counts; workshop assumption is $5.00 per wrong answer for the human cost calculation; actual human-review labor cost and review time remain workshop assumptions rather than measured business costs; the 500-currency-unit human-review threshold was approved for routing.
