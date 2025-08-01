# SIMD Benchmark in Python

This project demonstrates the performance difference between regular Python functions and Numba-accelerated SIMD functions using vectorization.

## Features

- Compare execution time of a normal (non-vectorized) function vs SIMD-accelerated function.
- Uses Numba's `vectorize` decorator with parallel target for SIMD support.
- Easy to extend and benchmark with different input sizes.

## Requirements

- Python 3.10 or higher
- Numba
- NumPy

## Installation
Clone the repository and install dependencies using pip:

```bash
git clone https://github.com/HNEhsan/simd-benchmark.git
cd simd_benchmark
pip install -r requirements.txt
python main.py
```

## Project Structure

```plaintext
simd_benchmark/
├── simd_benchmark/          # Main package with SIMD and non-SIMD implementations
│   ├── __init__.py
│   ├── vectorized.py        # SIMD accelerated functions
│   ├── non_vectorized.py    # Normal Python functions
│   └── benchmark.py         # Benchmarking utilities
├── main.py                  # Entry point script
├── requirements.txt         # Python dependencies
└── README.md      
```

## Usage

Run the benchmark to see speed comparison between normal and SIMD functions:

```bash
python main.py
```

## Example output

```
🔁 Time without SIMD: 1.2345 sec
⚡ Time with SIMD:    0.1234 sec

🚀 Speed-up: x10.00
```

## License

This project is licensed under the MIT License.  
See the [LICENSE](LICENSE) file for details.