"""Dataset provenance and assistant-target integrity checks."""
def validate(train, evaluation, sources):
    for row in train + evaluation:
        source=sources.get(row['source'])
        if source is None or not row['evidence'] or row['evidence'] not in source['text']:
            raise ValueError('Evidence is absent from immutable source')
    if any(sources[row['source']]['split']!='train' for row in train):
        raise ValueError('Held-out campaign leaked into training')
    prompts={row['prompt'].strip().casefold() for row in train}
    if any(row['prompt'].strip().casefold() in prompts for row in evaluation):
        raise ValueError('Evaluation prompt leaked into training')

def assistant_labels(prefix, full):
    if full[:len(prefix)] != prefix:
        raise ValueError('Chat template prefix mismatch')
    if len(full)<=len(prefix):
        raise ValueError('Empty assistant target')
    return [-100]*len(prefix)+full[len(prefix):]

def output_keys(records, expected):
    keys=set()
    for row in records:
        key=(row['id'],row['context'])
        if key in keys or key not in expected:raise ValueError('Duplicate or unknown output')
        keys.add(key)
    return keys
