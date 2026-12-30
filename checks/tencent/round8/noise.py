"""Use with GengCheck's match.py on an isolated directory of extracted JSONs."""
import match
import numpy as np

# Skip two earlier versions with the same paths in the local corpus.
rows = [r for n, group in match.load().items() if n >= 40 for r in group
        if r[0] not in ('ocr2', 'planning1')]
print('paths', len(rows))
a = np.diff(np.stack([r[4][:40] for r in rows]), 2)
a = (a / np.linalg.norm(a, axis=1)[:, None]).astype('f')
best = []
for base in range(0, 10000, 50):
    z = np.array([getattr(rng(seed), dist)(size=540)
                  for seed in range(base, base + 50)
                  for rng in [np.random.RandomState, np.random.default_rng]
                  for dist in ['normal', 'uniform']], dtype='f')
    windows = np.lib.stride_tricks.sliding_window_view(np.diff(z, 2), 38, axis=1)
    v = windows.reshape(-1, 38)
    scores = abs(np.einsum('ij,kj->ik', v / np.linalg.norm(v, axis=1)[:, None], a))
    assert np.isfinite(scores).all() and scores.max() < 1.00001
    i, j = np.unravel_index(scores.argmax(), scores.shape)
    best.append((float(scores[i, j]), int(base + i // 2004), int(i // 501 % 4),
                 int(i % 501), int(j)))
score, seed, method, offset, j = max(best)
print('best', score, seed, method, offset, rows[j][:3])
y = rows[j][4]
rng = [np.random.RandomState, np.random.default_rng][method // 2](seed)
z = getattr(rng, ['normal', 'uniform'][method % 2])(size=offset + len(y))[offset:]
for start, end in [(0, 40), (40, len(y)), (0, len(y))]:
    if end - start >= 4:
        print(start, end, np.corrcoef(np.diff(y[start:end], 2), np.diff(z[start:end], 2))[0, 1])
