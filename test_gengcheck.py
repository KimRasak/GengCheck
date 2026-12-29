from decimal import Decimal
from io import StringIO
import unittest
from gengcheck import check


class Checks(unittest.TestCase):
    def test_means(self):
        result = check(
            "means",
            StringIO("label,a,b,reported\nx,1,2,1.51\ny,1,2,1.52"),
            Decimal(".01"),
        )
        self.assertEqual([r["label"] for r in result["findings"]], ["y"])

    def test_metrics(self):
        result = check(
            "metrics", StringIO("label,current,ever\nx,.1,.2\ny,.3,.1"), Decimal(".001")
        )
        self.assertEqual(
            [r["rule"] for r in result["findings"]],
            ["current_exceeds_ever", "cumulative_decrease"],
        )

    def test_invalid(self):
        for value in ["NaN", "12", ""]:
            with self.assertRaises(ValueError):
                check(
                    "metrics", StringIO(f"label,current,ever\nx,{value},.2"), Decimal(0)
                )
