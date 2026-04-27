import sys
import time

import numpy as np


def heavy_calculation(n: int, chunk_size: int = 1_000_000) -> None:
    start_time = time.time()
    result = 0.0

    for start in range(0, n, chunk_size):
        end = min(start + chunk_size, n)
        values = np.arange(start, end, dtype=np.float64)
        result += np.sum(
            np.sin(values) + np.cos(values) + np.sqrt(values) + np.log(values + 1.0)
        )

    end_time = time.time()
    duration = end_time - start_time
    print("result: ", result)
    print(f"duration: {duration}s")
    print(f"{duration * 1e9 / n} ns per iteration")


if __name__ == "__main__":
    iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000_000
    heavy_calculation(iterations)
