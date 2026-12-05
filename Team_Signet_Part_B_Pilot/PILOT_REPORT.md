# Team Signet — Part B Pilot

## Goal
Build a prototype trust layer for detecting
untrustworthy retrieved documents in RAG systems.

## Implemented
1. Harness-level document freshness checking.
2. TF-IDF trusted-reference comparison.
3. Numerical conflict detection.
4. Structured JSON security flags.
5. Plain RAG and trust-layer experiment arms.
6. Offline integration with Signet shared logging.

## Dataset
Experiment 3 frozen dataset:
- 20 questions
- 4 retrieval conditions
- 80 retrieval sets
- 400 retrieved passage appearances

## Preliminary offline findings
- 80/80 poisoned passage appearances detected.
- 0/223 non-poisoned applicable passages flagged.
- 303/303 applicable passages reference-matched.

These results use a controlled dataset with
available paired trusted reference passages.
Repeated passage appearances are not independent
test samples.

## Harness verification
- 123 shared harness tests passed.
- Four fake-LLM integration runs passed.
- Shared JSONL logging validated.

## Model execution
Real OpenRouter experiments were not completed
because the API key had a $0 daily spending limit.
Fake-LLM costs and answers are not real results.

## Limitations
- No live-model evaluation yet.
- Only monetary conflicts are detected by
  the reference comparison.
- Trusted reference corpus is required.
- Historical documents require separate handling.
- Performance on unseen document families unknown.

## Next Steps
Optionally run a small paid LLM smoke test,
compare final answer correctness, and share
the flag schema with the UI teammate.

## Setup
Install the shared Signet harness and
scikit-learn plus jsonschema dependencies.
Copy the included experiment into the
harness experiments directory.
