"""Text-only supervised diagnostics, not a zero-shot test."""

import re
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline

s = Path("prompts.txt").read_text()
p = re.split(r"(?m)^(\d+)\s*\nGiven the image[^\n]*\n", s)[1:]
q = {int(i): v.strip().strip('"') for i, v in zip(p[::2], p[1::2])}
assert len(q) == 1523


def test(limit, shuffle=False, drop=False, readme=False):
    ids = [i for i in q if not drop or i <= 2300]
    X = np.array([q[i] for i in ids])
    y = np.array(
        [int((i <= 128 or i > 2000) if readme else (i < 128 or i >= 1154)) for i in ids]
    )
    groups = [re.sub("[^a-z]+", " ", x.lower()).strip()[:limit] for x in X]
    cv = StratifiedGroupKFold(5, shuffle=True, random_state=42)
    pred = np.full(len(y), -1)
    rng = np.random.default_rng(123)
    for train, heldout in cv.split(X, y, groups):
        assert {groups[i] for i in train}.isdisjoint({groups[i] for i in heldout})
        model = make_pipeline(
            TfidfVectorizer(analyzer="char", ngram_range=(2, 5), sublinear_tf=True),
            LogisticRegression(
                C=10,
                class_weight="balanced",
                max_iter=500,
                solver="liblinear",
                random_state=3,
            ),
        )
        pred[heldout] = model.fit(
            X[train], rng.permutation(y[train]) if shuffle else y[train]
        ).predict(X[heldout])
    assert (pred >= 0).all()
    print(
        "prefix",
        limit,
        "shuffle",
        shuffle,
        "drop70",
        drop,
        "readme_labels",
        readme,
        "groups",
        len(set(groups)),
        "correct",
        np.sum(y == pred),
        "of",
        len(y),
        "accuracy",
        round(np.mean(y == pred), 5),
        "balanced",
        round(balanced_accuracy_score(y, pred), 5),
    )


for k in [None, 16]:
    test(k)
    test(k, shuffle=True)
    test(k, drop=True)
    test(k, readme=True)
