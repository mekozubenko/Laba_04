import time
import statistics
import csv
from pathlib import Path

from report import generate_report
from src.algorithms.sorting import merge_sort, insertion_sort
from src.algorithms.generators import generate_sorted, generate_duplicates, generate_nearly_sorted, generate_random, generate_reversed

def measure_time(func, data, repeats=5):
    times = []
    for i in range(repeats):
        data_copy = data.copy()
        start = time.perf_counter()
        func(data_copy)
        end = time.perf_counter()
        times.append((end - start) * 1000)

    median = statistics.median(times)
    mean = statistics.mean(times)
    minimum = min(times)

    return median, mean, minimum

def run_benchmark():
    results = []
    sizes = [100, 1000, 10000]
    algorithms = [insertion_sort, merge_sort]
    generators = [generate_sorted, generate_duplicates, generate_nearly_sorted, generate_random, generate_reversed]

    for size in sizes:
        for generator in generators:
            data = generator(size, seed=42)
            for algorithm in algorithms:
                median, mean, minimum = measure_time(algorithm, data)

                results.append({
                    "algorithm": algorithm.__name__,
                    "generator": generator.__name__,
                    "size": size,
                    "median_ms": median,
                    "mean_ms": mean,
                    "min_ms": minimum
                })

    return results

def save_results(results):
    filename = Path(__file__).parent / "results.csv"

    fieldnames = [
        "algorithm",
        "generator",
        "size",
        "median_ms",
        "mean_ms",
        "min_ms"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

if __name__ == "__main__":
    results = run_benchmark()
    save_results(results)
    generate_report(results)

    print("Результаты сохранены в results.csv")
    print("Отчёт сохранён в report.md")