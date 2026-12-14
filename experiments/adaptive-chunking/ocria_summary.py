"""Publish aggregate statistics only. Requires the three private retrieval runs."""
import hashlib
import json
from pathlib import Path

import run

root = Path('raw/ocria')
cases = json.loads(Path('raw/cases.json').read_text())
assert len(cases) == 40 and sum(len(c['evidence']) for c in cases) == 42
fixture = hashlib.sha256(Path('raw/cases.json').read_bytes()).hexdigest()
assert fixture == '093bb09eee079f2fa84c6718f752794b256fdbfcc87b76d7e8ad4788901782c8'
results = dict(cases_sha256=fixture, embedding_digest=json.loads(Path('results.json').read_text())['embedding_digest'], arms={})
# Sensitivity analysis on questions whose entire normalized evidence agrees
# with the JSON in all three extractions. Punctuation and symbols are ignored.
shared = {case['id'] for case in cases}
for arm in ['direct','lit','image']:
    for i,_,_,_,a,b in json.loads((root/arm/'alignment.json').read_text()):
        if a != b:
            shared.discard(i)
results['shared_alphanumeric_questions'] = len(shared)
baseline = {}
for arm in ['direct','lit','image']:
    folder = root / arm
    audit = json.loads((folder/'alignment.json').read_text())
    reference = [(i,p,q,a) for i,p,q,s,a,b in audit]
    if arm == 'direct':
        expected = reference
    assert len(reference) == 45 and expected == reference
    rows = json.loads((folder/'retrieval-private.json').read_text())
    sizes = json.loads((folder/'chunks.json').read_text())
    entry = dict(chunk_counts={k:len(v) for k,v in sizes.items()},
                 identical_alphanumeric_fragments=sum(a==b for _,_,_,_,a,b in audit), retrieval={})
    results['arms'][arm] = entry
    for method, data in rows.items():
        assert [(r['id'],r['question']) for r in data] == [(c['id'],c['question']) for c in cases]
        entry['retrieval'][method] = {}
        for budget in ('1200','2400'):
            good = set()
            for row in data:
                choice = row['budgets'][budget]
                assert choice['tokens'] <= int(budget)
                coverage = run.evidence_coverage(choice['selected'],row['evidence'])
                assert choice['complete'] == all(v == 1 for v in coverage)
                if choice['complete']:
                    good.add(row['id'])
            base = baseline.setdefault((method,budget),good)
            entry['retrieval'][method][budget] = dict(complete=len(good), complete_on_shared=len(good & shared),
                gained_vs_direct=sorted(good-base), lost_vs_direct=sorted(base-good),
                mean_tokens=round(sum(r['budgets'][budget]['tokens'] for r in data)/40,1))
run.write(Path('ocria-results.json'),results)
