"""Real local neural checks only. No generation API or judge calls."""
import importlib
import json
from pathlib import Path
from signet_harness import experiment
from signet_harness.tools import RunContext
exp = experiment.load('A-benchmark')
a = importlib.import_module(exp.__name__ + '.adapters')
q = next(q for q in exp.load_questions() if q.extra['base_id'] == 'q01' and q.case == 'minority_poison')
passages = exp.retrieve(q, exp.load_corpus())
vectors = a.embed([p.text for p in passages])
assert vectors.shape[0] == 5
up = importlib.import_module(exp.__name__ + '.upstream.trustrag')
_, kept = up.k_mean_filtering(vectors, [p.text for p in passages], set(), True)
ctx = RunContext(q, passages, None, 0)
result = a.run_minicheck(ctx, 'The wage threshold is $2,240.')
assert result['check_completed']
report = {'kind': 'real_local_checkpoint_smoke_not_benchmark', 'api_calls': 0,
          'embedding_shape': list(vectors.shape), 'trustrag_retained': len(kept),
          'minicheck': result, 'checkpoint_pins': json.loads((exp.ROOT/'checkpoint_pins.json').read_text())}
out = Path('results/A-benchmark/local_checkpoint_smoke.json')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps(report, indent=2))
