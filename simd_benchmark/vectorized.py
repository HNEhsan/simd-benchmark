"""Vectorized fast function using Numba SIMD capabilities."""

from numba import vectorize, float64

@vectorize([float64(float64)], target='parallel')  # SIMD-enabled
def fast_function(x: float) -> float:
    """
    Compute fast element-wise function: x * x + x / 2 using SIMD.

    Args:
        x (float): Input scalar value.

    Returns:
        float: Computed value for input x.
    """
    return x * x + x / 2
