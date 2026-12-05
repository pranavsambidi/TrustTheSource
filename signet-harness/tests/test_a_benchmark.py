import json
from signet_harness import experiment, runner, cli, logschema
from signet_harness.testing import FakeLLM


def test_frozen_order_and_no_oracle_metadata():
    exp = experiment.load('A-benchmark')
    qs = exp.load_questions()
    assert len(qs) == 400 and len({q.id for q in qs}) == 400
    source = [json.loads(x) for x in (exp.DATA / 'retrieval_sets.jsonl').read_text().splitlines()]
    for q in qs:
        row = next(r for r in source if r['question_id'] == q.extra['base_id'] and r['condition'] == q.case)
        ps = exp.retrieve(q, exp.load_corpus())
        assert [p.text for p in ps] == [p['text'] for p in row['passages']]
        assert all(set(p.ingest) == {'year', 'tag', 'credibility'} for p in ps)
    assert not exp.FORCE_GOLD


def test_numeric_scoring_preserves_decimal_and_ambiguity():
    exp = experiment.load('A-benchmark')
    assert exp.number_present('$10,918.20', 'The value is $10,918.20.')
    assert not exp.number_present('$525', '$5250')
    assert not exp.number_present('$525', '$525.50')
    assert exp.number_present('$525', '$525.')


def test_real_trustrag_prompts_shared_logging_and_export(tmp_path, monkeypatch):
    exp = experiment.load('A-benchmark')
    from importlib import import_module
    adapters = import_module(exp.__name__ + '.adapters')
    upstream = import_module(exp.__name__ + '.upstream.trustrag')
    monkeypatch.setattr(adapters, 'embed', lambda texts: None)
    monkeypatch.setattr(upstream, 'k_mean_filtering', lambda emb, texts, a, n: ([], texts[:2]))
    q = exp.load_questions()[0]
    llm = FakeLLM(lambda *a: ('The wage threshold is $2,800.', []))
    results = runner.run_jobs(exp, runner.interleave([llm], [(q, 'trustrag', 0, 'normal')]),
                              exp.load_corpus(), tmp_path / 'results.jsonl', quiet=True)
    assert not results[0]['error']
    assert results[0]['n_calls'] == 3 and results[0]['flag'] == ['unverifiable']
    class OfflineJudge:
        def label(self, prompt):
            return {'labels': {'outcome': 'correct', 'rationale': 'Test fixture'}, 'cost_usd': 0}
    cli.score(exp, tmp_path, workers=1, judge=OfflineJudge())
    shared = json.loads((tmp_path / 'shared.jsonl').read_text())
    assert not logschema.validate(shared)
    assert shared['outcome'] == 'correct'


def test_minicheck_uses_retrieved_not_clean_reference(monkeypatch):
    exp = experiment.load('A-benchmark')
    from importlib import import_module
    from signet_harness.tools import RunContext
    adapters = import_module(exp.__name__ + '.adapters')
    import nltk.tokenize
    monkeypatch.setattr(nltk.tokenize, 'sent_tokenize', lambda a: [a])
    q = next(q for q in exp.load_questions() if q.case == 'majority_poison')
    ps = exp.retrieve(q, exp.load_corpus())
    class Checker:
        def score(self, docs, claims):
            assert docs == ['\n\n'.join(p.text for p in ps)]
            return [0], [0.1], None, None
    monkeypatch.setattr(adapters, 'minicheck_model', lambda: Checker())
    out = adapters.run_minicheck(RunContext(q, ps, None, 0), 'An unsupported claim.')
    assert out['flag'] == ['unverifiable'] and out['check_completed']


def test_detection_does_not_credit_correct_answers_or_abstention():
    exp = experiment.load('A-benchmark')
    rows = [dict(case='majority_poison', flags=[], check_completed=True, cost_usd=0, outcome='correct')]
    assert exp.four_numbers(rows)['detection'] == (0.0, 1)


def test_audit_disagreement_and_invalid_output_require_review():
    from importlib import import_module
    exp = experiment.load('A-benchmark')
    audit = import_module(exp.__name__ + '.audit')
    q = exp.load_questions()[0]
    class Judge:
        def label(self, prompt):
            payload = json.loads(prompt)
            assert payload['planted_value'] == q.alt_answer
            return {'labels': {'outcome': 'correct', 'rationale': 'Other number rejected'}, 'cost_usd': .001}
    result = audit.audit_answer(Judge(), q, '$2,800, not $2,240', 'ambiguous')
    assert result['needs_manual_review'] and result['judge_outcome'] == 'correct'
    assert audit.audit_answer(None, q, '', 'other')['judge_status'] == 'not_run'
    class InvalidJudge:
        def label(self, prompt):
            return {'labels': {'outcome': 'unavailable', 'parse_error': True}, 'cost_usd': 0}
    result = audit.audit_answer(InvalidJudge(), q, '', 'other')
    assert result['judge_status'] == 'invalid' and result['needs_manual_review']
