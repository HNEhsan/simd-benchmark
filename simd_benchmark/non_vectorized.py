"""Non-vectorized slow function for element-wise computation."""

import numpy as np

def slow_function(x: np.ndarray) -> np.ndarray:
    """
    Compute element-wise function: x * x + x / 2 without vectorization.

    Args:
        x (np.ndarray): Input array of floats.

    Returns:
        np.ndarray: Resulting array after computation.
    """
    return x * x + x / 2
