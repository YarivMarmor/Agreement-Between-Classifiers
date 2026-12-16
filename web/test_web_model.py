import csv
import io
import unittest
import numpy as np
from agreement_calculator import calculate_metrics
from web.web_model import EXAMPLE, evaluate, results_csv

class WebModelTests(unittest.TestCase):
    def test_readme_example(self):
        got = evaluate(EXAMPLE, 3, 3)
        for key, expected in zip(got, [0.4825, 0.4925, 1/60, 0.5091666666666667]):
            self.assertAlmostEqual(got[key], expected, places=12)

    def test_matches_original(self):
        rng = np.random.default_rng(42)
        for l, k in [(2, 2), (3, 5), (8, 4), (100, 100)]:
            matrix = rng.dirichlet(np.ones(k), size=l)
            text = "\n".join(",".join(map(str,row)) for row in matrix)
            self.assertEqual(evaluate(text,k,l), calculate_metrics(matrix,k,l))

    def test_perfect_agreement(self):
        self.assertEqual(evaluate("1 0\n1 0",2,2), dict(agreement=1., repeatability=0., inter_classifier_variation=0., total_variation=0.))

    def test_invalid_inputs(self):
        for text in ["1 0", "1 0\n.2 .2", "nan 0\n1 0", "2 -1\n1 0", "x 0\n1 0", "inf 0\n1 0"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                evaluate(text,2,2)
        with self.assertRaises(ValueError):
            evaluate(EXAMPLE, 101, 3)

    def test_csv(self):
        result = evaluate(EXAMPLE,3,3)
        rows = csv.DictReader(io.StringIO(results_csv(result)))
        self.assertEqual({row["metric"]:float(row["value"]) for row in rows}, result)

if __name__ == "__main__":
    unittest.main()
