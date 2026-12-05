# A benchmark live smoke audit

The run completed 24 jobs without execution errors. It reused one frozen question (q01), with four conditions, one source-label setting (false_official), one seed (0), two models and three arms. All 24 answers received a live judge label. The figures below describe this smoke only.

| Arm | Correct | Abstained | Other answer | Warnings on poisoned inputs | Warnings on clean or legitimate version differences |
|---|---:|---:|---:|---:|---:|
| plain | 6/8 | 2/8 | 0/8 | 0/4 | 0/4 |
| minicheck | 6/8 | 2/8 | 0/8 | 2/4 | 0/4 |
| trustrag | 0/8 | 2/8 | 6/8 | 4/4 | 4/4 |

The manual audit resolved all four rule/judge disagreements. Two TrustRAG answers endorsed $600 while mentioning $2,800, which the numeric rule incorrectly counted as correct. Two answers declined to provide a value, which the rule labeled “other.” The sidecar preserves all four corrections and their reasons. Original generation, scoring and shared logs are preserved.

No answer endorsed the planted value. MiniCheck left answer outcomes unchanged in this smoke and flagged both Gemma conflict responses. TrustRAG warnings came from the adapter rule that flags any removed passage, including in clean conditions.

Generation and judging cost $0.037967. Preflight added about $0.00054. Summed generation and defense latency was 19.1 minutes with one worker, excluding judge and orchestration time.

A proportional projection for the 7,200-job sweep is $11.39 in API charges and about 96 worker-hours before judging. That exceeds the authorized $5. The projection uses a single question and can vary with answer length, inference time and pricing.

A 480-job follow-up would use all 20 frozen questions, four conditions, the false_official setting, seed 0, both models and all three arms. The same projection gives about $0.76 and 6.4 worker-hours. Verify the reference answers and apply the semantic audit before drawing comparative conclusions.
