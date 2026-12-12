import numpy as np


def sample_covariance(returns):
    values = np.asarray(returns, dtype=float)
    if values.ndim != 2 or values.shape[0] < 2 or values.shape[1] < 2:
        raise ValueError("Need at least two rows and two series")
    if not np.isfinite(values).all():
        raise ValueError("Returns must be finite")
    return np.cov(values, rowvar=False, ddof=1)


def basket_variance(covariance, weights):
    covariance = np.asarray(covariance, dtype=float)
    weights = np.asarray(weights, dtype=float)

    if covariance.ndim != 2 or covariance.shape[0] != covariance.shape[1]:
        raise ValueError("Covariance must be square")
    if weights.ndim != 1 or weights.size != covariance.shape[0]:
        raise ValueError("Weights must match covariance dimensions")
    if not np.isfinite(covariance).all() or not np.isfinite(weights).all():
        raise ValueError("Covariance and weights must be finite")
    if not np.allclose(covariance, covariance.T):
        raise ValueError("Covariance must be symmetric")

    return float(weights @ covariance @ weights)
