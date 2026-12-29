import unittest
import numpy as np
from match import signature, pairs, noise


def row(name, y):
    return name, 0, 1, signature(y), y, np.arange(len(y))


class Controls(unittest.TestCase):
    def test_scaled_and_unrelated(self):
        rng = np.random.default_rng(56)
        y = rng.normal(size=64)
        hits = list(
            pairs([row("a", y), row("b", 3 * y + 4), row("c", rng.normal(size=64))])
        )
        self.assertEqual(len(hits), 1)
        self.assertLess(hits[0][-1], 1e-10)

    def test_linear(self):
        self.assertIsNone(signature(np.arange(100)))

    def test_known_generator(self):
        y = np.random.default_rng(42).normal(size=68)[4:]
        hits = list(
            noise([row("a", y), row("b", np.random.default_rng(889).normal(size=64))])
        )
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0][4:], (42, "default_rng", "normal", 4))
