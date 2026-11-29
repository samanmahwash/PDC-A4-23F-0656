"""Run serial and multiprocessing summation benchmarks and save raw timings."""
from __future__ import annotations
import sys
import csv
import multiprocessing as mp
import statistics
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
SIZES = [10**6, 10**7, 10**8]
PROCESSES = [1, 2, 4, 8]
REPEATS = 5


def sum_range(bounds: tuple[int, int]) -> int:
    """Return the sum of the half-open interval [start, stop)."""
    start, stop = bounds
    return sum(range(start, stop))


def serial_sum(n: int) -> int:
    return sum(range(1, n + 1))


def parallel_sum(n: int, workers: int) -> int:
    """Split 1..n into balanced, non-overlapping ranges and sum in workers."""
    quotient, remainder = divmod(n, workers)
    tasks = []
    start = 1
    for worker in range(workers):
        length = quotient + (worker < remainder)
        stop = start + length
        tasks.append((start, stop))
        start = stop
    with mp.Pool(processes=workers) as pool:
        partials = pool.map(sum_range, tasks)
    return sum(partials)


def timed_call(function, *args):
    start = time.perf_counter()
    result = function(*args)
    elapsed = time.perf_counter() - start
    return result, elapsed

def run_analysis() -> None:
    if str(ROOT / "src") not in sys.path:
        sys.path.insert(0, str(ROOT / "src"))

    from metrics import main as run_metrics
    from plot import main as run_plots

    run_metrics()
    run_plots()

def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    rows = []

    for n in SIZES:
        expected = n * (n + 1) // 2

        for run in range(1, REPEATS + 1):
            result, elapsed = timed_call(serial_sum, n)
            if result != expected:
                raise RuntimeError(f"Serial verification failed for n={n}")
            rows.append(["serial", n, 1, run, f"{elapsed:.9f}"])

        for workers in PROCESSES:
            for run in range(1, REPEATS + 1):
                result, elapsed = timed_call(parallel_sum, n, workers)
                if result != expected:
                    raise RuntimeError(
                        f"Parallel verification failed for n={n}, p={workers}"
                    )
                rows.append(["parallel", n, workers, run, f"{elapsed:.9f}"])

    output = RESULTS / "raw_timings.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["workload", "n", "p", "run", "time_sec"])
        writer.writerows(rows)

    print(f"Saved {len(rows)} timing measurements to {output}")
    print("All serial and parallel sums passed verification.")
    run_analysis()

if __name__ == "__main__":
    mp.freeze_support()
    main()
