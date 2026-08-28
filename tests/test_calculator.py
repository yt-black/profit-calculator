"""profit_calculator 的自动化测试。"""

import unittest

from profit_calculator import calculate_profit


class CalculateProfitTests(unittest.TestCase):
    def test_design_document_example(self) -> None:
        result = calculate_profit(100, 35, 12, 0.15, 0.10, 0.05)

        self.assertAlmostEqual(result["net_profit"], 23.0)
        self.assertAlmostEqual(result["profit_margin"], 0.23)
        self.assertAlmostEqual(result["total_cost"], 77.0)
        self.assertEqual(
            result["breakdown"],
            {
                "cost": 35.0,
                "shipping": 12.0,
                "platform_fee": 15.0,
                "ad_cost": 10.0,
                "return_loss": 5.0,
            },
        )

    def test_zero_profit_boundary(self) -> None:
        result = calculate_profit(100, 50, 20, 0.10, 0.10, 0.10)

        self.assertAlmostEqual(result["net_profit"], 0.0)
        self.assertAlmostEqual(result["profit_margin"], 0.0)
        self.assertAlmostEqual(result["total_cost"], 100.0)

    def test_invalid_inputs(self) -> None:
        invalid_cases = (
            (0, 35, 12, 0.15, 0.10, 0.05),
            (100, -1, 12, 0.15, 0.10, 0.05),
            (100, 35, 12, 1.01, 0.10, 0.05),
            (100, 35, 12, 0.15, float("nan"), 0.05),
        )
        for values in invalid_cases:
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    calculate_profit(*values)

        with self.assertRaises(TypeError):
            calculate_profit("100", 35, 12, 0.15, 0.10, 0.05)


if __name__ == "__main__":
    unittest.main()
