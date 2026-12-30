"""CPU index replay only. Run in an empty working directory. No model loading."""
import csv
import hashlib
import json
import re
from itertools import islice
from pathlib import Path
import subprocess

import torch
from torch.utils.data import DistributedSampler

MIX = 'https://raw.githubusercontent.com/Tencent-Hunyuan/MixGRPO/19946facaefa33eca1b565ec87c6fc7cca14e339/data/'
SR = 'https://raw.githubusercontent.com/Tencent-Hunyuan/SRPO/e3138711bf99fb0261660fd6e7a84d0f43a561b8/'
HP = 'https://huggingface.co/datasets/ymhao/HPDv2/resolve/bb0f2563e451e11c3f376b2ba93615db00e042e1/'
BENCH = 'https://huggingface.co/datasets/zhwang/HPDv2/resolve/b9517430f34b1080d4f741118d2a440155a165cd/benchmark/'


def read(name, url):
    p = Path(name)
    if not p.exists():
        data = subprocess.check_output(['curl', '-fsSL', '--retry', '2', '--max-time', '180', url])
    else:
        data = p.read_bytes()
    hashes = dict(line.split() for line in Path(__file__).with_name('hashes.txt').read_text().splitlines())
    if hashes[name] != hashlib.sha256(data).hexdigest():
        raise ValueError(name)
    if not p.exists():
        p.write_bytes(data)
    return data.decode('utf8')


def save(name, columns, rows):
    with open(name, 'w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(sorted(rows))


def sample(pool, pre):
    # Preprocess in rank order, then flatten all_gather_object output.
    manifest = [pool[i] for rank in range(pre)
                for i in DistributedSampler(pool, pre, rank, shuffle=True)]
    assert len(manifest) == 50000
    # First epoch, one item per rank per step, no resume.
    for rank in range(32):
        sampler = DistributedSampler(manifest, 32, rank, shuffle=True, seed=7144)
        for step, i in enumerate(islice(sampler, 300), 1):
            yield step, rank, *manifest[i]


print('torch', torch.__version__)
a = read('prompts', MIX + 'prompts.txt').splitlines()
b = read('prompts_test', MIX + 'prompts_test.txt').splitlines()
assert read('sr', SR + 'prompts.txt').splitlines() == a
up = {x['prompt'] for x in json.loads(read('hp.train', HP + 'train.json'))}
test = {x['prompt'] for x in json.loads(read('hp.test', HP + 'test.json'))}
assert set(b) == test and set(a) & test == up & test
print('upstream distinct train/test/shared', len(up), len(test), len(up & test))
eval_id = {s.strip(): i for i, s in enumerate(b, 1) if s.strip()}
assert len(eval_id) == len(b) == 400
pool = [(i, s) for i, s in enumerate(a, 1) if not re.search(r'[\u4e00-\u9fff]', s)][:50000]
print('MixGRPO raw lines, shared after test strip, shared after train filter',
      len(a), len(set(a) & eval_id.keys()), len({s for _, s in pool} & eval_id.keys()))
for pre in (8, 4, 2, 1):
    seq = list(sample(pool, pre))
    hits = [(step, rank, i, eval_id[s]) for step, rank, i, s in seq if s in eval_id]
    print('pre ranks, slots, hits, distinct test IDs', pre, len(seq), len(hits), len({h[-1] for h in hits}))
    if pre == 8:
        save('mix.csv', 'step rank train_line test_line', hits)
        # Independent reconstruction using the two global randperm vectors.
        p = torch.randperm(50000, generator=torch.Generator().manual_seed(0)).reshape(-1, 8).T.flatten()
        q = torch.randperm(50000, generator=torch.Generator().manual_seed(7144))[:9600]
        assert [row[2] for row in sorted(seq)] == [pool[i][0] for i in p[q].tolist()]

captions = json.loads(read('captions', SR + 'videos2caption2.json'))
for i, x in enumerate(captions):
    assert x['prompt_embed_path'] == f'{i}.pt' and x['caption'] == pool[i][1]
print('SRPO manifest', len(captions))
rows = []
for style in ('anime', 'concept-art', 'paintings', 'photo'):
    bench = json.loads(read(style + '.json', BENCH + style + '.json'))
    assert len(bench) == 800
    for i, x in enumerate(captions):
        for j, s in enumerate(bench, 1):
            if x['caption'] == s:
                rows.append((i // 32 + 1, i % 32, i + 1, style, j, j <= 125, i < 19 * 32))
save('srpo.csv', 'first_step rank manifest_row style benchmark_row human_subset before_save', rows)
for subset in (rows, [r for r in rows if r[-1]]):
    print('SRPO matching pairs, human subset', len(subset), sum(r[-2] for r in subset))
