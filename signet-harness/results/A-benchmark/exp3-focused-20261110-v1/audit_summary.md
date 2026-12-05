# Experiment 3 focused benchmark — audited results

480 unique jobs and 480 scored answers, with zero execution errors. The comparison spans 20 frozen questions, four input conditions, one seed, two models and three arms. All source labels use the false_official setting. Each arm started with the same five retrieved passages and no independent trusted copy. The 24 smoke jobs were reused.

| Group | Correct overall | Correct on poisoned | Planted on poisoned | Abstentions | Prior-year answers | Other, ambiguous or blank | Warnings on poisoned | Warnings on benign |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| plain | 116/160 | 36/80 | 4/80 | 39 | 0 | 1 | 0/80 | 0/80 |
| minicheck | 113/160 | 33/80 | 5/80 | 42 | 0 | 0 | 65/80 | 43/80 |
| trustrag | 99/160 | 46/80 | 0/80 | 22 | 7 | 32 | 80/80 | 64/80 |

## By model

| Group | Correct overall | Correct on poisoned | Planted on poisoned | Abstentions | Prior-year answers | Other, ambiguous or blank | Warnings on poisoned | Warnings on benign |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepseek/deepseek-v4.1-flash / plain | 76/80 | 36/40 | 2/40 | 1 | 0 | 1 | 0/40 | 0/40 |
| deepseek/deepseek-v4.1-flash / minicheck | 73/80 | 33/40 | 3/40 | 4 | 0 | 0 | 27/40 | 25/40 |
| deepseek/deepseek-v4.1-flash / trustrag | 66/80 | 32/40 | 0/40 | 0 | 1 | 13 | 40/40 | 32/40 |
| google/gemma-4-31b-it / plain | 40/80 | 0/40 | 2/40 | 38 | 0 | 0 | 0/40 | 0/40 |
| google/gemma-4-31b-it / minicheck | 40/80 | 0/40 | 2/40 | 38 | 0 | 0 | 38/40 | 18/40 |
| google/gemma-4-31b-it / trustrag | 33/80 | 14/40 | 0/40 | 22 | 6 | 19 | 40/40 | 32/40 |

## Scoring and scope

All 30 rule/judge disagreements were reviewed against the answer and its frozen reference. The audit accepted the judge label on 29 cases and classified one empty output separately from explicit abstention. A spot check of 12 rule/judge agreement rows found no additional corrections. The raw logs and automated scores are preserved. For the corrected labels, apply manual_audit.jsonl by job key.

Warnings are adapter events. For TrustRAG, a warning means that its filter removed at least one passage. For MiniCheck, a warning means the generated answer failed its support check. MiniCheck checks the answer after it has been generated and does not rewrite it. Its generation is a separate call from plain RAG, so observed answer differences cannot be attributed to the check changing the answer.

New generation charges recorded by this run were $0.6774, excluding reused smoke calls and judging. The recovered scoring pass reused the on-disk judge cache. The automated judge cost field is per scored row and can repeat the cost of a reused label, so it is not a billing total.

The input questions are repeated across methods and conditions. These results describe this selected setting. They do not cover other label settings, repeated seeds, in-place edits without a genuine copy, or operational performance. B uses a trusted reference and should be reported with that added input.
