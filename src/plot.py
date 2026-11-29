"""Generate the four required plots and a combined dashboard."""
from __future__ import annotations

import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "results" / "metrics.csv"
FIGURES = ROOT / "figures"


def load_rows():
    with METRICS.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def grouped(rows, field):
    result = {}
    for row in rows:
        n = int(row["n"])
        result.setdefault(n, []).append(
            (int(row["p"]), float(row[field]))
        )
    for values in result.values():
        values.sort()
    return result


def draw(ax, groups, ylabel, title, ideal=False):
    for n, values in sorted(groups.items()):
        xs = [x for x, _ in values]
        ys = [y for _, y in values]
        ax.plot(xs, ys, marker="o", label=f"n={n:,}")
    if ideal:
        ps = sorted({x for values in groups.values() for x, _ in values})
        if ps:
            ax.plot(ps, ps, "--", label="Ideal linear speedup")
    ax.set_title(title)
    ax.set_xlabel("Number of processes (p)")
    ax.set_ylabel(ylabel)
    ax.set_xticks([1, 2, 4, 8])
    ax.grid(True, alpha=0.3)
    ax.legend()


def main():
    FIGURES.mkdir(exist_ok=True)
    rows = load_rows()
    plots = [
        ("parallel_time_sec", "Execution time (seconds)", "Execution Time vs Processes",
         "execution_time.png", False),
        ("speedup", "Speedup (dimensionless)", "Speedup vs Processes",
         "speedup.png", True),
        ("efficiency", "Efficiency (dimensionless)", "Efficiency vs Processes",
         "efficiency.png", False),
        ("overhead", "Total overhead (seconds)", "Total Overhead vs Processes",
         "overhead.png", False),
    ]

    groups_by_field = {}
    for field, ylabel, title, filename, ideal in plots:
        groups = grouped(rows, field)
        groups_by_field[field] = groups
        fig, ax = plt.subplots(figsize=(8, 5))
        draw(ax, groups, ylabel, title, ideal)
        fig.tight_layout()
        fig.savefig(FIGURES / filename, dpi=160)
        plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    for ax, (field, ylabel, title, _, ideal) in zip(axes.flat, plots):
        draw(ax, groups_by_field[field], ylabel, title, ideal)
    fig.suptitle("Parallel Performance Analysis Dashboard")
    fig.tight_layout()
    fig.savefig(FIGURES / "dashboard.png", dpi=160)
    plt.close(fig)
    print(f"Saved 5 figures in {FIGURES}")


if __name__ == "__main__":
    main()
