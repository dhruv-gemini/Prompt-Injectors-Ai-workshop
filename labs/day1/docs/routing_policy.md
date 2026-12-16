# Model routing policy

**One sentence:** Start with the mini model, escalate to luna after a failed/uncertain result or disagreement, and send policy-sensitive or system-failed invoices to a finance operations reviewer.

| Condition | Route to | Logged as |
|---|---|---|
| Standard document; validation and rule checks pass | mini | small |
| Validation fails after one repair | luna | strong |
| subtotal + tax does not equal total | human | human |
| Repeated runs disagree on a field | luna | strong |
| Document incomplete or contradictory | human | human |
| Amount above limit: 500 currency units | human | human |
| Primary provider unavailable (breaker open) | luna fallback if available | strong |
| Fallback also fails | human | human |

Human review: who Finance operations reviewer  how fast Same business day  what context they see task ID, routing reasons, invoice text, model output, validation result, and cost/tokens

Thresholds were decided on (date/time) 2026-12-14 BEFORE the final run, from failure types: mini had 73.3% mean accuracy and failed on layouts, missing PO fields, currencies, credit notes, and decoy values; luna and routed achieved 100% accuracy, so policy-sensitive or uncertain cases escalate to luna and all amounts above 500 currency units go to human review. This amount threshold is a proposed business-policy value for team approval.
