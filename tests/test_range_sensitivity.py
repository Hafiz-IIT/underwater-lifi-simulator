import unittest

from run_range_sensitivity import run_sensitivity


class RangeSensitivityTests(unittest.TestCase):
    def test_sensitivity_grid_reports_all_water_conditions(self):
        result = run_sensitivity(
            waters=("clear", "coastal", "turbid"),
            powers=(0.01,), noises=(1e-6,),
        )
        self.assertEqual(len(result["conditions"]), 3)
        self.assertLess(
            result["summary"]["clear"]["mean_range_m"],
            200.0,
        )
        self.assertGreater(
            result["summary"]["clear"]["mean_range_m"],
            result["summary"]["turbid"]["mean_range_m"],
        )

    def test_higher_power_does_not_reduce_range(self):
        result = run_sensitivity(
            waters=("clear",), powers=(0.005, 0.01, 0.02), noises=(1e-6,),
        )
        ranges = [row["max_distance_m"] for row in result["conditions"]]
        self.assertEqual(ranges, sorted(ranges))

    def test_invalid_empty_grid_is_rejected(self):
        with self.assertRaises(ValueError):
            run_sensitivity(waters=(), powers=(0.01,), noises=(1e-6,))


if __name__ == "__main__":
    unittest.main()
