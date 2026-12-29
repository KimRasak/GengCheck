import runpy
import unittest
from pathlib import Path


script = Path(__file__).parent / '.agents/skills/gengcheck/scripts/count_range.py'
count_range = runpy.run_path(str(script))['count_range']


class TestCountRange(unittest.TestCase):
    def test_group_vs_item(self):
        self.assertEqual(count_range(1000, '81.64%')['status'], 'incompatible')
        self.assertEqual(count_range(5000, '0.8164')['inclusive_count_range'], [4082, 4082])

    def test_precision_and_ties(self):
        self.assertEqual(count_range(3, '33%')['status'], 'possible')
        self.assertEqual(count_range(3, '33.0%')['status'], 'incompatible')
        self.assertEqual(count_range(8, '12%')['status'], 'tie_only')
        self.assertEqual(count_range(8, '13%')['status'], 'tie_only')

    def test_clipping(self):
        self.assertEqual(count_range(1000, '0%')['inclusive_count_range'], [0, 5])
        self.assertEqual(count_range(1000, '100%')['inclusive_count_range'], [995, 1000])

    def test_invalid_inputs(self):
        for n, value in [(0, '1'), (-1, '0'), (3, '81.64'), (1, '101%'), (3, 'NaN')]:
            with self.assertRaises(ValueError):
                count_range(n, value)
