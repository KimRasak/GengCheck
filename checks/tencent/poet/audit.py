"""Offline POET artifact checks. See README for pinned sources. No model calls."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import duckdb


HASHES = {
    'rank_tree.py': 'f77361fb4702dc5c484ccdd9a100f1ed52a6e888108d4f083ee59942179d9dc2',
    'run_eval.sh': 'b7fe8c29b3a3762a90520308f1260553a540a5084123fdde19fcf49044169aae',
    'poetry_tree.json': '9d88eceb254c3993d65c97b7ef6caf0ce1a7612e50fa1a261d1691fc7df929d6',
    'poet_tree_train.parquet': 'e2c467e2f0988fe76c8cd24902bde013df7855d47a6811521f06c627854bf91c',
    'poet_tree_test.parquet': '327375a8172930e2b4997aed332d3b46307879dcf7925b9759595733a6bcf7a9',
}


def split(path):
    rows = duckdb.read_parquet(str(path)).project(
        'prompt[2].content, reward_model.ground_truth, extra_info').fetchall()
    groups = {}
    duplicates = []
    for prompt, gold, info in rows:
        candidates = prompt.split('【参考样本】')[0]
        entries = re.split(r'\nID:(\d+)\n', candidates)
        poems = [block.split('诗歌:\n', 1)[1].strip() for block in entries[2::2]]
        label = json.loads(gold)
        ranks = label['gold_ranks']
        gid = info['group_id']
        if (gid in groups or entries[1::2] != label['ids'] or not all(poems)
                or len(poems) != info['num_poems']
                or sorted(ranks) != list(range(1, len(poems) + 1))):
            raise ValueError(gid)
        groups[gid] = tuple(p for _, p in sorted(zip(ranks, poems)))
        if len(set(poems)) < len(poems):
            duplicates.append(gid)
    print(path.name, len(groups), 'lengths', Counter(map(len, groups.values())),
          'duplicate-text groups', len(duplicates), duplicates)
    return groups


# Run the pinned upstream file in an isolated interpreter, replacing only the
# llm_client module. No upstream project dependencies or network needed.
HARNESS = '''
import json, runpy, sys, types, logging, random
logging.disable(logging.CRITICAL)
random.seed(17)
client = types.ModuleType('common.llm_client')
calls = []
def fake(*args, **kwargs):
    calls.append(1)
    raise RuntimeError('controlled offline failure')
client.call_LLM = fake
client.format_token_cost_summary = lambda: ''
client.get_token_cost_summary = lambda: {}
sys.modules['common.llm_client'] = client
m = runpy.run_path('rank_tree.py')
with open(sys.argv[1], encoding='utf-8') as f:
    entries, _ = m['expand_poetry_tree_to_poems'](json.load(f))
groups = {}
for entry in entries:
    groups.setdefault(entry['round'], []).append(entry['poem'])
with open('expanded.json', 'w', encoding='utf-8') as f:
    json.dump(groups, f, ensure_ascii=False)
sys.argv = ['rank_tree.py', '--input', 'sample.json', '--output', 'out.json', '--rank-mode', 'batch']
m['main']()
with open('out.json', encoding='utf-8') as f:
    reviews = json.load(f)[0]['reviews']
gold = [p['position'] for p in reviews]
pred = [p['rank'] for p in reviews]
acc = m['calculate_accuracy']
print('failed calls',len(calls),'gold',gold,'fallback',pred,'accuracy',acc(gold,pred),
      'rho',m['calculate_spearman_correlation'](gold,pred))
print('one swap:',acc([1,2,3,4,5],[2,1,3,4,5]))
if len(calls) != 10 or gold != [1,2,3,4,5] or pred != gold:
    raise ValueError('Unexpected fallback')
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    folder = parser.parse_args().directory
    for name, digest in HASHES.items():
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Different version: ' + name)
    node = {'children': []}
    for i in reversed(range(1, 6)):
        node = {'children': [dict(node, poem=f'example{i}', poet_id=str(i))]}
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / 'pyproject.toml').touch()
        (d / 'rank_tree.py').write_bytes((folder / 'rank_tree.py').read_bytes())
        (d / 'sample.json').write_text(json.dumps([{'id': 1, 'tree': node}]))
        subprocess.run([sys.executable, '-I', '-S', '-c', HARNESS,
                        (folder / 'poetry_tree.json').resolve()], cwd=d, check=True)
        expanded = json.loads((d / 'expanded.json').read_bytes())
    tree = {k: tuple(v) for k, v in expanded.items()}
    print('tree', len(tree), Counter(map(len, tree.values())))
    train, test = [split(folder / f'poet_tree_{s}.parquet') for s in ['train', 'test']]
    print('train/test intersections: IDs', len(train.keys() & test.keys()),
          'unordered poem groups', len({tuple(sorted(g)) for g in train.values()}
                                       & {tuple(sorted(g)) for g in test.values()}))
    for name, groups in [('train', train), ('test', test)]:
        print(name, 'same group ID and all texts in gold order in tree',
              sum(tree.get(k) == v for k, v in groups.items()))
    print('11-1: equal texts at ranks 2 and 4:', test['11-1'][1] == test['11-1'][3])


if __name__ == '__main__':
    main()
