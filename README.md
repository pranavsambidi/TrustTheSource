# Trust the Source — experiment archive

Team Signet, University of Florida Innovating for Defense. This repository collects the experiment code, frozen inputs, recorded runs, audits, and prototype materials available in the team's local project workspace. It is a snapshot of the supplied work, with upstream provenance recorded in `source_repositories.json`.

## Start here

| Work | Location | Evidence and scope |
| --- | --- | --- |
| Early Experiments 1–3 | [Team_Signet_Experiments](Team_Signet_Experiments/) | Poison propagation, defense strategies, and forged source-label tests. Includes real-model runs, pilots, and explicitly simulated runs. See `EXPERIMENTS.md` and `EXP3_README.md`. |
| Shared harness | [signet-harness](signet-harness/) | Common clients, model configuration, experiment adapters, tests, scoring and logging. Includes local A-benchmark changes and the judge updates used for the recorded evaluation. |
| A — defense benchmark | [adapter and instructions](signet-harness/experiments/A-benchmark/) · [audited results](signet-harness/results/A-benchmark/exp3-focused-20261110-v1/audit_summary.md) | 480 completed jobs across two models, three arms, four conditions and 20 frozen questions, with one seed and forged-official labels. All 30 automated scoring disagreements were manually adjudicated. The larger planned sweep was not run. |
| Track 2 — freshness | [trust-the-source-track2](trust-the-source-track2/) | Original closure archive, code and run records. The same track is also preserved in the shared harness. See `CLOSURE_REPORT.md` for the tested scope and limitations. |
| B — trust-layer pilot | [Team_Signet_Part_B_Pilot](Team_Signet_Part_B_Pilot/) | Trusted-reference detector and offline integration artifacts. Detector results concern passage appearances under the available-reference assumption. See `PILOT_REPORT.md` and the review below. |
| C — warning interface | [trust-the-source-frontend](trust-the-source-frontend/) | Saved-response demo interface, fixtures and local server. This snapshot does not establish live pipeline integration or completed analyst testing. |
| Frozen Experiment 3 inputs | [exp3_frozen_v1](exp3_frozen_v1/) | Original supplied frozen dataset, manifests and supporting PDFs. Copies inside experiment directories are preserved. |
| Earlier supplied snapshots | [signet_experiments](signet_experiments/) · [signet_experiments 2](signet_experiments%202/) | Original earlier packages, retained for reproducibility and historical comparison. |
| Evidence reviews | [reviews](reviews/) | Reviews explaining the A results, B pilot assumptions and original experiment packages. |

## How to interpret the records

- `results_sim` and runs configured with a simulated backend are scripted plumbing checks. They do not measure language-model performance.
- The A benchmark supplies the same frozen retrieved passages to each arm. Poisoned copies coexist with a genuine copy. These results do not establish detection of quiet edits when no correct comparison exists.
- TrustRAG warnings are adapter events recording passage removal. MiniCheck warnings record failed answer-support checks. Correct answers, warnings and planted answers are separate outcomes.
- B's detector has an additional trusted-reference input. Its counts cannot be treated as a matched comparison against A without accounting for that input.
- Repeated questions and passage appearances are not independent users, documents or field trials. Public-document test results do not establish operational deployment or mission improvement.
- Historical README status statements are preserved. For A's final focused-run status, use the November 10 `audit_summary.md` linked above, which supersedes its smoke-stage setup notes.
- Some later presentations discuss additional team experiments, including Experiment 4. Runnable code and raw logs for those later experiments were not present in the copied source folders, so this archive does not claim to contain them.

## Reproduce and inspect

Follow the README inside the relevant experiment directory. For the shared harness and A benchmark:

```sh
cd signet-harness
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[test]' -r experiments/A-benchmark/requirements.txt
python -m pytest -q
```

Model checkpoints must be downloaded separately using the pinned provenance and setup instructions. Configure API credentials locally through the environment. Paid runs require your own API account and budget. Reading the stored results does not require API calls.

For the saved-response interface:

```sh
cd trust-the-source-frontend
python3 server.py
```

Then open `http://localhost:8000`.

## Archive contents and attribution

`archive_manifest.json` records SHA-256 hashes and sizes for the copied source files. `source_repositories.json` records upstream URLs, base commits and whether local changes were included. Nested Git histories, credentials, virtual environments, model caches and duplicate ZIP bundles are omitted.

Original experiment files and notices are retained. TrustRAG's included upstream license is in `signet-harness/experiments/A-benchmark/upstream/LICENSE.TrustRAG`. Consult the upstream repositories and their terms before redistributing or commercially using third-party components. No new blanket license is asserted over the combined archive.
