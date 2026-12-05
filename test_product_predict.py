import unittest

from src.product_predict import validate_inputs, predict_demand
from src.ga_scheduler import optimize_schedule


class TestGenOpt(unittest.TestCase):

    def test_normal_input(self):
        self.assertEqual(
            validate_inputs(18, 30, 10),
            (18, 30, 10)
        )

    def test_boundary_input(self):
        self.assertEqual(
            validate_inputs(23, 60, 0),
            (23, 60, 0)
        )

    def test_missing_input(self):
        with self.assertRaises(ValueError):
            validate_inputs(18, "", 10)

    def test_invalid_hour(self):
        with self.assertRaises(ValueError):
            validate_inputs(25, 30, 10)

    def test_negative_tariff(self):
        with self.assertRaises(ValueError):
            validate_inputs(18, 30, -5)

    def test_ann_prediction(self):
        self.assertGreaterEqual(
            predict_demand(18, 30, 10), 0
        )

    def test_ga_schedule(self):
        tariffs = [4]*6 + [6]*12 + [10]*4 + [6]*2

        result = optimize_schedule(
            2.0, 2, 18, 24, tariffs
        )

        self.assertEqual(result["start_hour"], 22)
        self.assertEqual(result["optimized_cost"], 24)
        self.assertEqual(result["savings"], 16)

    def test_impossible_schedule(self):
        with self.assertRaises(ValueError):
            optimize_schedule(
                2.0, 5, 18, 20, [6]*24
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)