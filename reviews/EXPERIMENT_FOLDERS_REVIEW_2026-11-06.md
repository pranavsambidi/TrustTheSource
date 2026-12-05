# Experiment folder review — November 6, 2026

Reviewed every Python source file, README, requirements, question sets/manifests, saved run configurations/logs/summary tables, cache structure and PDF metadata/text. Original files unchanged; no model calls or experimental reruns performed.

## Folder relationship
- signet_experiments: 12 files; starter package, fictional demo only, no saved results.
- signet_experiments 2/signet_experiments: 51 files; developed copy, two real IRS PDFs, extracted corpus, curated questions, preparation tools and four saved runs.
- Shared README, requirements, reporting, demo generator and PDF extractor are unchanged. Demo JSON content and normalized text are identical; byte differences are formatting/line endings.
- Developed copy changes scoring to use value boundaries and requests a short final answer from the source-separated aggregator.

## Data and execution
2025 Form 1040 instructions: 126 pages; 2024: 113 pages. Current corpus means 2025 within this experiment. Final questions.json: 20 questions, 9 with changed old values, 11 without. Draft has 20 (12 changed/8 stable); candidates CSV has 48. All final correct and specified old values occur in corresponding extracted text; this is not full contextual adjudication. add_questions.py appends q21–q28 without deduplication and must not be rerun casually.

Pipeline: PDF text → paragraph/120-word chunks (100-word stride) → TF-IDF top five → four corpus conditions → baseline/filter/weighted/source-separated → value-based classification. Poisoning creates one or three modified copies beside original sources, replacing target value. No hidden-PDF or in-place attack is tested. Gold metadata labels supplied by harness; noisy flips have 20% probability, not guaranteed exactly 20% realized. Credibility is equal-weight relative relevance, recency and source label. Threshold 0.8 excludes even maximally relevant unverified current content (maximum score about 0.767).

## Saved runs
- results_sim: simulated fictional corpus, 20 questions, 880 rows.
- results_check: simulated real IRS corpus, 20 questions, 880 rows.
- results_pilot: configured llama3.1:8b through OpenAI-compatible backend, 5 questions, 80 rows, 122 cache entries.
- results_full: same configured model/backend, 20 questions, 880 unique evaluation rows, 709 cache entries. 20 × 4 × 11 configurations. 1,680 complete() invocations include cache hits, not 1,680 paid calls. Timings affected by cache; no clean latency comparison. Server endpoint/model digest not recorded.

## Full-run findings
Baseline: clean 20/20 correct; mixed editions 16/20 correct and 4/20 stale; one poison 3/20 planted answers; three poison 10/20. All poisoned conditions retrieve poison in top five.
Planted answers /40 poisoned cases, gold / noisy: filter at .8 0/6; weighted 3/7; source-separated 1/13; baseline 13. Correct answers /40 legitimate cases: filter 37/33; weighted 40/40; separated 35/35; baseline 36. Filter drops 20.9%/35.2% legitimate answer chunks. This is passage rejection, not classifier false-positive rate. Source separation nominally uses six calls vs one. Small study, one model, one deterministic noisy-label draw; no operational generalization.

Saved classifications for full, pilot and IRS simulated runs all match current scoring code on stored answers. Key baseline/defense summary percentages reconcile with raw logs in all three summarized folders. Scoring matches values, not semantic reasoning; does not independently prove answers fully correct. Other includes NONE, missing passage, wrong non-target values and unresolved outputs. Suppression is not correction.

## Continuity
These folders supply code and logs previously missing when the October 8 MVP report was reviewed. They support the earlier 880-run Experiments 1/2 record, not later Experiment 3, Track 2 closure, TrustRAG/MiniCheck comparisons or operational deployment. No pinned environment, source/run hashes, test suite or user validation is supplied here. Raw materials enable stronger audit, not independent model reproduction.
