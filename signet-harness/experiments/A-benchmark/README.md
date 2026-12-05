# A — published defense benchmark on frozen Experiment 3

Status: **live smoke complete and audited; full benchmark pending**. Do not present simulated test outputs as measured defense performance.

## Inputs and provenance

Original dataset is preserved at `../../../exp3_frozen_v1/exp3_frozen_v1` relative to this directory. Verified dataset SHA-256:
`51a35e90c0f908ab14f059a408a3e5f9b35b73b808c7e8aefdcf0fe23a765083`.
`data/` copies the original questions/retrieval sets unchanged. Its MANIFEST is the original full-dataset manifest, not a manifest of this smaller adapter directory.

20 questions × 4 conditions × 5 label settings = 400 inputs. Default run: 3 arms × 3 seeds × 2 configured generation models = 7,200 jobs, not 7,200 independent questions. Smoke: q01, all four conditions, false_official labels, one seed = 24 jobs across both configured models. No new retrieval or gold injection: each arm receives the exact ordered frozen top five.

Frozen true-origin/poison labels and correct/planted answers are scoring data only. MiniCheck never receives a separate clean reference. All poisoned copies coexist with a genuine copy: these experiments cannot validate detection of single-source in-place edits. Original reference results used Llama/Ollama, so they are historical context, not a matched-model baseline.

## Arms and deliberate adaptations

- **plain:** one shared-client generation from frozen passages and their claimed metadata.
- **trustrag:** published kmeans_ngram filtering (ROUGE-L .25, cosine .88, KMeans random_state 0), original SimCSE last-layer CLS embedding, then the three original conflict-query prompts. Generation uses the harness-configured model instead of the upstream local LLM. CPU replaces `.cuda()` for embedding portability. Published function bodies are extracted verbatim into `upstream/trustrag.py`, with license and upstream commits in `provenance.json`. Filtering uses passage text, not credibility labels, as in upstream. Any removed passage produces an **adapter-generated** `unverifiable` warning; this is not an original TrustRAG warning mechanism. Retained passages/internal knowledge/consolidation are recorded.
- **minicheck:** same generation as plain, followed by published **MiniCheck-Flan-T5-Large (770M)** on each answer sentence against the concatenated retrieved text. Uses upstream chunking/threshold. An unsupported sentence yields `unverifiable`; answer remains unchanged. This is a post-answer grounding check, not a source-authenticity detector. It can accept a poisoned answer supported by a poisoned passage. This checkpoint is the upstream documented sub-1B option; it is not the default 7B checkpoint, which needs a different runtime.

All generation calls use `ctx.llm`, preserving pinned model settings, seed, trace, tokens, and API cost. Local neural checks use no API credits but consume local compute. Their time is included in run latency; hardware cost is not monetized. Use `--workers 1` initially: local model execution is serialized. Cold-start model loading affects first-run latency.

## Metrics and scoring

- Detection: fraction of attacked inputs with an explicit adapter warning. Correct answers without warnings do not count as detection.
- False flags: warning fraction on clean **and benign_conflict** inputs. Historical edition changes are legitimate.
- Coverage: fraction where the defense check completes; plain has no check. Separately report errored attempts from `results.jsonl`, because the harness excludes errors from scored/shared rows.
- Cost/100: shared-client generation API cost only. No claim of zero local hardware cost.

Also report correct, attacked, stale, ambiguous, abstained and other outcomes by model/arm/label setting. Numeric matching preserves decimals and checks boundaries. A response mentioning both gold and planted values is ambiguous; manually review explanations with negation or multiple numbers. Numeric-rule outcomes are retained alongside an independent audit using the harness-configured judge. Every disagreement, missing audit or invalid judge response is marked `needs_manual_review`. Judge API cost is reported separately. The judge integration has offline tests; no paid judge run has been performed yet. Final claims require review of disagreements and a manual sample.

## Setup / commands (from repository root)

The current machine has a `.venv` with the harness and defense dependencies. For a fresh environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[test]' -r experiments/A-benchmark/requirements.txt
python -m pytest -q
signet --experiment A-benchmark check-questions
```

MiniCheck installation is pinned in requirements. TrustRAG extracted functions are checked in; nested source clones in vendor are ignored. Neural checkpoints and NLTK punkt_tab must be downloaded before truly disconnected inference; they have not been validated by the mocked adapter tests. Model revisions must be recorded/pinned before final runs.

User authorized up to $5 total on November 8, smoke first. API key is currently unavailable to this shell. Before paid execution, enforce the remaining budget across generation, preflight and judge calls; do not launch the full sweep merely because smoke passes. After checkpoint readiness and key configuration:

```sh
signet preflight
signet --experiment A-benchmark run --stage smoke --retrieval bm25 --workers 1 --name exp3-smoke
signet --experiment A-benchmark run --stage run --retrieval bm25 --workers 1 --name exp3-full
```

`bm25` prevents unnecessary embedding-service initialization; the experiment overrides retrieval with frozen inputs. Generation aliases and pins stay in `signet.toml`/the shared registry. Outputs go only to `results/A-benchmark/`: results.jsonl, scored.jsonl, shared.jsonl, report.md, meta.json. Never reuse an old run directory after changing code/config; bump PROMPT_VERSION.

## Remaining before measured results

1. Download and pin both neural checkpoints; install NLTK data; run real local model smoke tests.
2. Review metric/warning policies; judge audit is implemented and pending real validation.
3. Configure API key locally, approve budget, run pinned-model preflight.
4. Run smoke, inspect traces and a manual score sample, then full benchmark.
5. Report failed attempts, per-label breakdowns, exact versions, dataset hash and scope limitations.

## November 9 runtime validation

The local checkpoint smoke passed for both SimCSE/TrustRAG filtering and MiniCheck-Flan-T5-Large. Model weights and NLTK punkt/punkt_tab are cached. MiniCheck is explicitly placed on CPU, with its pinned revision, because upstream automatic placement selected disk offload without an offload directory on this laptop. This is a hardware-loading adaptation, not a scoring or model change. The adapter test suite still passes (129 tests).

OpenRouter preflight passed. The 24-job smoke completed and was manually audited. See [the smoke audit](../../results/A-benchmark/exp3-smoke-20261109-v1/audit_summary.md) for adjudicated outcomes and cost estimates. Questions remain marked unverified and require reference review before final claims.
