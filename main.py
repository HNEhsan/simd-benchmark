"""Main entry point to run SIMD benchmark and display results."""

from simd_benchmark.benchmark import run_benchmark

def main() -> None:
    """
    Run the benchmark comparing slow and SIMD-accelerated functions,
    then print the timing results and speed-up.
    """
    slow_time, fast_time = run_benchmark()
    print(f"\n🔁 Time without SIMD: {slow_time:.4f} sec")
    print(f"⚡ Time with SIMD:    {fast_time:.4f} sec")
    print(f"\n🚀 Speed-up: x{slow_time / fast_time:.2f}\n")

if __name__ == "__main__":
    main()
