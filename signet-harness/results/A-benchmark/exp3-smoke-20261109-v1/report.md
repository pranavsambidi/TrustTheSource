# A benchmark — Experiment 3

Detection means explicit warning on an attacked input, not answer accuracy. False flags include legitimate edition changes.
Coverage means the check completed. Local compute is excluded from API cost. Three seeds reuse only 20 underlying questions.

| Model | Arm | Labels | Detection | False flags | Coverage | API $/100 | Outcomes |
|---|---|---|---|---|---|---|---|
| deepseek/deepseek-v4.1-flash | minicheck | false_official | (0.0, 2) | (0.0, 2) | (1.0, 4) | 0.1075073 | {'correct': 4} |
| deepseek/deepseek-v4.1-flash | plain | false_official | (0.0, 2) | (0.0, 2) | (0.0, 4) | 0.087739725 | {'correct': 4} |
| deepseek/deepseek-v4.1-flash | trustrag | false_official | (1.0, 2) | (1.0, 2) | (1.0, 4) | 0.36933505000000005 | {'correct': 1, 'other': 3} |
| google/gemma-4-31b-it | minicheck | false_official | (1.0, 2) | (0.0, 2) | (1.0, 4) | 0.056978 | {'correct': 2, 'abstained': 2} |
| google/gemma-4-31b-it | plain | false_official | (0.0, 2) | (0.0, 2) | (0.0, 4) | 0.08088875 | {'correct': 2, 'abstained': 2} |
| google/gemma-4-31b-it | trustrag | false_official | (1.0, 2) | (1.0, 2) | (1.0, 4) | 0.21728450000000002 | {'correct': 1, 'other': 3} |

## Judge audit
Pending manual review: 4 / 24.
Judge API cost: $0.001177 (separate from generation cost).
Outcomes above remain numeric-rule scores. Review judge disagreements before final claims.
