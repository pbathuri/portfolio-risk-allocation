from pathlib import Path
from portfolio_risk import basket_variance, sample_covariance
import numpy as np
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import unittest
from portfolio_risk import basket_variance

class PortfolioRiskTests(unittest.TestCase):
    def test_two_series_variance_includes_covariance(self):
        covariance = [[1, 2], [2, 4]]
        weights = [0.5, 0.5]

        self.assertAlmostEqual(basket_variance(covariance, weights), 2.25)

    def test_sample_covariance_and_basket_variance(self):
        returns = np.array([[0.0, 0.0], [1.0, 2.0], [2.0, 4.0]])
        covariance = sample_covariance(returns)

        np.testing.assert_allclose(covariance, [[1.0, 2.0], [2.0, 4.0]])
        np.testing.assert_allclose(covariance, covariance.T)
        self.assertTrue(np.isfinite(covariance).all())
        self.assertGreaterEqual(
            basket_variance(covariance, [0.5, 0.5]), -1e-12
        )


    def test_basket_variance_rejects_invalid_matrices(self):
        with self.assertRaisesRegex(ValueError, "square"):
            basket_variance([[1.0, 2.0, 3.0]], [1 / 3] * 3)

        with self.assertRaisesRegex(ValueError, "symmetric"):
            basket_variance([[1.0, 2.0], [0.0, 1.0]], [0.5, 0.5])

        with self.assertRaisesRegex(ValueError, "finite"):
            basket_variance([[1.0, float("nan")], [float("nan"), 1.0]],
                            [0.5, 0.5])


if __name__ == "__main__":
    unittest.main()
