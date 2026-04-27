import math
import time


def heavy_calculation(n: int) -> None:
    start_time = time.time()
    result = 0.0

    for i in range(n):
        result += math.sin(i) + math.cos(i) + math.sqrt(i) + math.log(i + 1)

    end_time = time.time()
    duration = end_time - start_time
    print("result: ", result)
    print(f"duration: {duration}s")
    print(f"{duration * 1e9 / n} ns per iteration")


if __name__ == "__main__":
    heavy_calculation(100_000_000)
