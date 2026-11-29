
"""Calculate performance metrics using median timings for each (n, p)."""
from __future__ import annotations

import csv
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "results" / "raw_timings.csv"
OUT = ROOT / "results" / "metrics.csv"


def calculate_metrics(serial_time: float, parallel_time: float, p: int) -> dict:
    speedup = serial_time / parallel_time
    efficiency = speedup / p
    cost = p * parallel_time
    overhead = cost - serial_time

    if p == 1:
        serial_fraction = 1.0
    elif speedup <= 0 or speedup > p:
        serial_fraction = None
    else:
        serial_fraction = (
            (1 / speedup - 1 / p) / (1 - 1 / p)
        )

    return {
        "speedup": speedup,
        "efficiency": efficiency,
        "cost": cost,
        "overhead": overhead,
        "serial_fraction": serial_fraction,
    }


def main() -> None:
    samples = defaultdict(list)

    with RAW.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            samples[
                (int(row["n"]), row["workload"], int(row["p"]))
            ].append(float(row["time_sec"]))

    serial_medians = {
        n: statistics.median(values)
        for (n, workload, p), values in samples.items()
        if workload == "serial"
    }

    rows = []

    for (n, workload, p), values in sorted(samples.items()):
        if workload != "parallel":
            continue

        serial_time = serial_medians[n]
        parallel_time = statistics.median(values)

        metrics = calculate_metrics(serial_time, parallel_time, p)

        rows.append({
            "workload": workload,
            "n": n,
            "p": p,
            "serial_time_sec": serial_time,
            "parallel_time_sec": parallel_time,
            **metrics,
        })

    fields = [
        "workload", "n", "p", "serial_time_sec",
        "parallel_time_sec", "speedup", "efficiency",
        "cost", "overhead", "serial_fraction"
    ]

    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()

        for row in rows:
            writer.writerow({
                k: f"{v:.9f}" if isinstance(v, float) else
                "" if v is None else v
                for k, v in row.items()
            })

    print("\nPERFORMANCE METRICS (median of 5 runs)")
    print(
        f"{'n':>10} {'p':>3} {'Ts(s)':>10} {'Tp(s)':>10} "
        f"{'Speedup':>9} {'Eff.':>9} {'Cost(s)':>10} "
        f"{'Overhead':>10} {'f':>9}"
    )

    for row in rows:
        fraction = (
            f"{row['serial_fraction']:.3f}"
            if row["serial_fraction"] is not None
            else "N/A"
        )

        print(
            f"{row['n']:>10} {row['p']:>3} "
            f"{row['serial_time_sec']:>10.5f} "
            f"{row['parallel_time_sec']:>10.5f} "
            f"{row['speedup']:>9.3f} "
            f"{row['efficiency']:>9.3f} "
            f"{row['cost']:>10.5f} "
            f"{row['overhead']:>10.5f} "
            f"{fraction:>9}"
        )

    print(f"\nSaved metrics to {OUT}")


if __name__ == "__main__":
    main()
