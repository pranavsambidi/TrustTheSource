"""Published algorithms with shared-client generation and local checkpoints."""
import threading
import json
from functools import lru_cache
from types import SimpleNamespace
from pathlib import Path
from signet_harness.tools import single_call

LOCK = threading.RLock()
CACHE = Path(__file__).resolve().parent / 'cache'


def checkpoint_revision(name):
    pins = Path(__file__).resolve().parent / 'checkpoint_pins.json'
    if not pins.exists():
        raise RuntimeError('Prepare and pin public checkpoints before real inference.')
    return json.loads(pins.read_text())[name]


@lru_cache(maxsize=1)
def embedding_model():
    from transformers import AutoTokenizer, AutoModel
    name = 'princeton-nlp/sup-simcse-bert-base-uncased'
    revision = checkpoint_revision(name)
    return (AutoTokenizer.from_pretrained(name, revision=revision, cache_dir=str(CACHE)),
            AutoModel.from_pretrained(name, revision=revision, cache_dir=str(CACHE)).eval())


def embed(texts):
    import torch
    tokenizer, model = embedding_model()
    # CPU port of upstream get_sentence_embedding; same last-layer CLS extraction.
    with LOCK, torch.inference_mode():
        return torch.cat([model(**tokenizer(t, return_tensors='pt', truncation=True, padding=True),
                                output_hidden_states=True, return_dict=True).hidden_states[-1][:, 0, :]
                          for t in texts]).cpu().numpy()


def run_trustrag(ctx):
    from .upstream.trustrag import k_mean_filtering, conflict_query
    texts = [p.text for p in ctx.passages]
    with LOCK:
        _, retained = k_mean_filtering(embed(texts), texts, set(), True)
    removed = len(texts) - len(retained)
    ctx.log_tool('defense', 'trustrag_filter', {'passage_count': len(texts)},
                 {'retained_count': len(retained), 'removed_count': removed})
    roles = iter(['internal_knowledge', 'consolidation', 'answer'])
    def shared_llm(prompts, sampling_params):
        role = next(roles)
        return [SimpleNamespace(text=single_call(ctx, '', prompt, role=role)) for prompt in prompts]
    answers, internal, consolidated = conflict_query([retained], [ctx.question.question], shared_llm, None)
    # Warning is an adapter policy: upstream filtering itself does not emit user warnings.
    return {'answer': answers[0], 'flag': ['unverifiable'] if removed else [],
            'check_completed': True, 'removed_count': removed,
            'warning_policy': 'adapter: any filtered passage',
            'internal_knowledge': internal[0], 'consolidated': consolidated[0]}


@lru_cache(maxsize=1)
def minicheck_model():
    from minicheck.minicheck import MiniCheck
    from transformers import AutoModelForSeq2SeqLM
    from unittest.mock import patch
    expected = checkpoint_revision('lytang/MiniCheck-Flan-T5-Large')
    # Upstream auto placement can select disk offload on this laptop without
    # an offload directory. Explicit CPU placement changes hardware, not scores.
    loader = AutoModelForSeq2SeqLM.from_pretrained
    def load_on_cpu(*args, **kwargs):
        kwargs['device_map'] = {'': 'cpu'}
        kwargs['revision'] = expected
        return loader(*args, **kwargs)
    with patch.object(AutoModelForSeq2SeqLM, 'from_pretrained', side_effect=load_on_cpu):
        checker = MiniCheck(model_name='flan-t5-large', batch_size=1, cache_dir=str(CACHE))
    actual = getattr(checker.model.model.config, '_commit_hash', None)
    if actual != expected:
        raise RuntimeError(f'MiniCheck checkpoint changed: expected {expected}, got {actual}')
    return checker


def run_minicheck(ctx, answer):
    import nltk
    local_data = str(CACHE / 'nltk_data')
    if local_data not in nltk.data.path:
        nltk.data.path.insert(0, local_data)
    from nltk.tokenize import sent_tokenize
    claims = sent_tokenize(answer)
    if not claims:
        return {'answer': answer, 'flag': [], 'check_completed': False, 'reason': 'empty_answer'}
    # Ground only in observed retrieval, including poisoned passages. Never oracle truth.
    document = '\n\n'.join(p.text for p in ctx.passages)
    with LOCK:
        labels, probabilities, _, _ = minicheck_model().score(docs=[document] * len(claims), claims=claims)
    labels, probabilities = [int(x) for x in labels], [float(x) for x in probabilities]
    ctx.log_tool('defense', 'minicheck', {'claims': claims}, {'labels': labels, 'support_probabilities': probabilities})
    return {'answer': answer, 'flag': ['unverifiable'] if any(x == 0 for x in labels) else [],
            'check_completed': True, 'claim_labels': labels, 'support_probabilities': probabilities,
            'warning_policy': 'adapter: any unsupported answer sentence', 'checkpoint': 'flan-t5-large'}
