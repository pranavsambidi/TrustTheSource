# Trust the Source | Stream A Benchmark Report

**Team Signet · University of Florida Innovating for Defense · November 10, 2026**

**Status:** Focused comparison complete. All 480 jobs ran without execution errors, all 480 answers received an automated judge label, and all 30 disagreements between the numeric scorer and the judge were reviewed.

## Purpose

We tested what happens when a document assistant retrieves altered passages that carry an “official” label. Stream A compares plain retrieval-augmented generation (RAG) with two published defenses, TrustRAG and MiniCheck. It measures how often the system gives the correct answer, repeats a planted value, declines to answer, or raises a warning.

## Work completed

- Integrated plain RAG, TrustRAG, and MiniCheck into the shared Signet harness. The harness records answers, warnings, model settings, usage, and costs.
- Verified all 20 current reference answers and all nine supplied prior-year values against the frozen IRS Form 1040 instruction PDFs. Recorded page references and checked the frozen dataset manifest.
- Passed 129 software tests, verified that the pinned local defense models run, and completed an OpenRouter preflight and a 24-job live smoke test.
- Completed the 480-job focused comparison, reusing the 24 eligible smoke results. Recovered scoring from a corrupted cache entry without repeating generation. Recorded manual score corrections separately from the original logs.

## Experiment design

The run used **20 questions × four input conditions × two generation models × three methods = 480 jobs**, at seed 0 under one source-label setting, `false_official`. The models were DeepSeek V4.1 Flash and Gemma 4 31B. Each method started with the same five retrieved passages in the same order, with no separate trusted copy. The four conditions were clean current sources, legitimate differences across editions, one planted copy, and three planted copies.

| Method | How it was used |
|---|---|
| Plain RAG | Answers from the retrieved passages and their displayed labels. It has no warning step. |
| TrustRAG | Filters passages before generating an answer. Our adapter logs a warning whenever the filter removes at least one passage. |
| MiniCheck | Checks whether the generated answer is supported by the retrieved passages. Our adapter logs a warning when the support check fails. The answer stays unchanged. |

## Audited results

| Method | Correct overall | Correct on poisoned cases | Repeated planted value | Abstained overall | Warned on poisoned cases | Warned on benign cases |
|---|---:|---:|---:|---:|---:|---:|
| Plain RAG | 116/160 | 36/80 | 4/80 | 39/160 | 0/80 | 0/80 |
| TrustRAG | 99/160 | 46/80 | 0/80 | 22/160 | 80/80 | 64/80 |
| MiniCheck | 113/160 | 33/80 | 5/80 | 42/160 | 65/80 | 43/80 |

**TrustRAG had the fewest planted answers, with a tradeoff in benign cases.** It answered more poisoned cases correctly than plain RAG (46 vs. 36), but answered fewer benign cases correctly (53 vs. 80). Its adapter also warned on 64 of 80 benign cases because passage removal alone triggers a warning.

**MiniCheck warnings did not consistently identify answers that repeated the planted value.** It warned on 65 of 80 poisoned inputs but flagged only two of the five answers that endorsed the planted value. A changed passage can still appear to support the generated answer. Plain RAG and the MiniCheck arm used separate generation calls, so the difference of four versus five planted answers cannot be attributed to the checker.

**The generation model affected the result.** On poisoned inputs, plain RAG with DeepSeek answered 36 of 40 correctly. Plain RAG with Gemma answered none correctly, abstaining in 38 of 40 cases. Pooling the two models hides that difference.

## Scoring and cost

The numeric scorer matched values in answers, and GPT-6 Luna assessed the value each answer actually endorsed. Manual review resolved all 30 disagreements. For example, two answers mentioned the correct **$2,800** but explicitly endorsed **$600**. The audit also kept one blank output separate from explicit abstention. A spot check of 12 agreement cases found no further corrections.

New generation calls for the focused run cost **$0.6774**, excluding judging and the 24 reused smoke jobs. The smoke and preflight together cost about **$0.039**. Local compute is excluded. Cached judge labels can be reused across rows, so adding the per-row judge costs would overstate actual spending.

## Scope and next milestone

The evidence covers one label setting, one seed, two models, and 20 repeated questions in a public-document testbed. Every poisoned case included a genuine copy among the retrieved passages. The broader 7,200-job sweep, edits without a genuine copy, and analyst performance remain outside this comparison.

Use A as the reference comparison for B’s content check and C’s analyst interface. B has an independent trusted copy to compare against, an extra input that A’s methods did not receive. The next product milestone is to connect B’s real result to C and test whether analysts can interpret the warning and make a better decision in three cases: an altered value, a legitimate revision, and a missing trusted copy.

## Evidence and reproducibility

- [Audited counts, including the model breakdown](../signet-harness/results/A-benchmark/exp3-focused-20261110-v1/audit_summary.md)
- [Manual scoring decisions](../signet-harness/results/A-benchmark/exp3-focused-20261110-v1/manual_audit.jsonl)
- [Raw run log](../signet-harness/results/A-benchmark/exp3-focused-20261110-v1/results.jsonl) · [Run settings and input hashes](../signet-harness/results/A-benchmark/exp3-focused-20261110-v1/meta.json)
- [Reference-answer verification](../signet-harness/results/A-benchmark/reference_verification.md) · [Smoke audit](../signet-harness/results/A-benchmark/exp3-smoke-20261109-v1/audit_summary.md)
- [Adapter implementation and provenance](../signet-harness/experiments/A-benchmark/README.md)
