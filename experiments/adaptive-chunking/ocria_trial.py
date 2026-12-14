"""Run from experiments/adaptive-chunking after extracting the numbered pages."""
import json
import os
import sys
from difflib import SequenceMatcher
from pathlib import Path

import run

root = Path('raw/ocria')
os.environ.setdefault('TIKTOKEN_CACHE_DIR', str(Path('raw/tiktoken-cache').resolve()))


def compact(text):
    offsets = [i for i, c in enumerate(text) if c.isascii() and c.isalnum()]
    return ''.join(text[i].lower() for i in offsets), offsets


def align(pages, cases):
    text, coords = '', []
    for doc in pages:
        clean, offsets = compact(doc['text'])
        text += clean
        coords.extend((doc['id'], i) for i in offsets)
    audit = []
    for case in cases:
        spans = []
        # These quotes cross a physical page break. Exclude unrelated
        # columns and page furniture between the two fragments.
        split = {'q17':'and by the promises', 'q23':'as many opponents',
                 'q24':'as many opponents'}.get(case['id'])
        items = case['evidence']
        if split:
            raw = items[0]['quote']
            cut = raw.index(split)
            items = [{'quote':raw[:cut]}, {'quote':raw[cut:]}]
        for item in items:
            quote, _ = compact(item['quote'])
            # Estimate start by voting with unique fragments across the full PDF.
            votes = run.Counter()
            for i in range(0, len(quote)-9, 4):
                fragment = quote[i:i+10]
                pos = text.find(fragment)
                if pos >= 0 and text.find(fragment, pos+1) < 0:
                    votes[pos-i] += 1
            center = votes.most_common(1)[0][0]
            left = max(0, center-400)
            window = text[left:center+len(quote)+400]
            hits = [b for b in SequenceMatcher(None, quote, window, autojunk=False).get_matching_blocks() if b.size >= 5]
            first, last = hits[0], hits[-1]
            a = left + first.b - first.a
            b = left + last.b + len(quote) - last.a
            if case['id'] == 'q34':
                b = text.index('stone', b-12, b+20)+5
            if case['id'] == 'q02':
                a = text.rindex('r', a-1, a+3)
            p, start = coords[a]
            q, end = coords[b-1]
            # LiteParse may interleave a neighboring table mid-word (q31).
            if case['id'] == 'q31' and '<table>' in pages[int(p)-1]['text'][start:end+1]:
                doc = pages[int(p)-1]['text']
                before = doc.index('<table>', start)
                after = doc.index('</table>', before)+8
                for lo,hi in [(start,before),(after,end+1)]:
                    spans.append(dict(doc_id=p, start=lo, end=hi, quote=doc[lo:hi]))
                matched = compact(doc[start:before]+doc[after:end+1])[0]
                audit.append([case['id'],p,q,round(SequenceMatcher(None,quote,matched,autojunk=False).ratio(),4),quote,matched])
                continue
            matched = text[a:b]
            score = SequenceMatcher(None, quote, matched, autojunk=False).ratio()
            audit.append([case['id'], p, q, round(score,4), quote, matched])
            for k in range(int(p), int(q)+1):
                doc = pages[k-1]
                lo = start if k == int(p) else 0
                hi = end+1 if k == int(q) else len(doc['text'])
                spans.append(dict(doc_id=doc['id'], start=lo, end=hi, quote=doc['text'][lo:hi]))
        case['evidence'] = spans
    return audit


def main(arm, mode):
    folder = root / arm
    docs = []
    for i in range(1,147):
        name = f'{i:03}'
        text = (folder / (name+'.md')).read_text().strip()
        docs.append(dict(id=name, text=text, blocks=[dict(start=0, end=len(text), path=[f'Page {i}'])]))
    cases = json.loads(Path('raw/cases.json').read_text())
    audit = align(docs, cases)
    run.write(folder/'alignment.json', audit)
    run.write(folder/'cases.json', cases)
    corpus = {'documents':[d for d in docs if d['text']]}
    run.validate_cases(cases, corpus)
    run.METHODS = ('fixed_600','recursive_600','recursive_1100')
    chunks = run.prepare_chunks(corpus, run.upstream_modules(Path('.upstream')))
    print(arm, {m:len(c) for m,c in chunks.items()}, flush=True)
    run.write(folder/'chunks.json',chunks)
    if mode == 'retrieve':
        engine = run.Embedder('http://192.168.1.121:11434','qwen3-embedding:0.6b',root/'cache.sqlite3')
        assert engine.identity == json.loads(Path('results.json').read_text())['embedding_digest']
        scores, _ = run.retrieve(cases,chunks,engine,[1200,2400],folder)
        run.write(folder/'scores.json',scores)


if __name__ == '__main__':
    main(*sys.argv[1:])
