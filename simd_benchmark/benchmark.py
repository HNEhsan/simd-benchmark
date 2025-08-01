"""Benchmark module to compare slow and fast functions."""

import time
from typing import Tuple
import numpy as np
from simd_benchmark.vectorized import fast_function
from simd_benchmark.non_vectorized import slow_function


def run_benchmark(size: int = 10_000_000) -> Tuple[float, float]:
    """
    Run benchmark comparing slow and SIMD-accelerated fast functions.

    Args:
        size (int, optional): Number of elements in input array. Defaults to 10_000_000.

    Returns:
        Tuple[float, float]: Execution times for slow_function and fast_function respectively.
    """
    data = np.random.rand(size).astype(np.float64)

    start = time.perf_counter()
    result_slow = slow_function(data)
    slow_time = time.perf_counter() - start

    start = time.perf_counter()
    result_fast = fast_function(data)
    fast_time = time.perf_counter() - start

    assert np.allclose(
        result_slow, result_fast), "Mismatch between slow and fast function results!"

    return slow_time, fast_time
