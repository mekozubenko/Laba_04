import csv
from pathlib import Path


folder = Path(__file__).parent


def load_results():
    results = []

    with open(folder / "results.csv", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            results.append(row)

    return results


def write_table(file, results, generator):
    file.write("## " + generator + "\n\n")
    file.write("| Алгоритм | Размер | Медиана | Среднее | Минимум | Рост |\n")
    file.write("|---|---|---|---|---|---|\n")

    for algorithm in ["insertion_sort", "merge_sort"]:
        measurements = {}
        for row in results:
            if row["generator"] == generator and row["algorithm"] == algorithm:
                size = int(row["size"])
                if size in measurements:
                    raise ValueError("Повтор измерения для одного размера")
                measurements[size] = row
        previous = 0
        for size in sorted(measurements):
            row = measurements[size]

            median = float(row["median_ms"])
            mean = float(row["mean_ms"])
            minimum = float(row["min_ms"])

            growth = "—"
            if previous > 0:
                ratio = round(median / previous, 2)
                growth = str(ratio) + "×"

            previous = median

            file.write(f"| {algorithm} | {size} | {round(median, 4)} ")
            file.write(f"| {round(mean, 4)} | {round(minimum, 4)} | {growth} |\n")

    file.write("\n")


def compare_sorts(file, results, generator):
    insertion = {}
    merge = {}

    for row in results:
        if row["generator"] == generator:
            size = int(row["size"])
            if row["algorithm"] == "insertion_sort":
                insertion[size] = float(row["median_ms"])
            if row["algorithm"] == "merge_sort":
                merge[size] = float(row["median_ms"])

    largest = 0
    for size in insertion:
        if size in merge and size > largest:
            largest = size

    if largest == 0:
        return

    a = insertion[largest]
    b = merge[largest]

    if a == b:
        conclusion = "медианы совпали"
    elif a == 0 or b == 0:
        conclusion = "одна медиана равна нулю, отношение не определено"
    elif a < b:
        conclusion = "быстрее вставки, преимущество " + str(round(b / a, 1)) + "×"
    else:
        conclusion = "быстрее слияние, преимущество " + str(round(a / b, 1)) + "×"

    file.write(f"- {generator}, n = {largest} — {conclusion}.\n")


def generate_report(results):
    generators = []
    for row in results:
        name = row["generator"]
        if name not in generators:
            generators.append(name)

    filename = folder / "report.md"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("# Сравнение сортировок\n\n")
        file.write("Время указано в миллисекундах. [Исходные данные](results.csv).\n\n")
        file.write("Рост показывает, во сколько раз изменилась медиана ")
        file.write("по сравнению с предыдущим размером для того же алгоритма.\n\n")

        for generator in generators:
            write_table(file, results, generator)

        file.write("## Сравнение по медиане\n\n")
        for generator in generators:
            compare_sorts(file, results, generator)

        file.write("\n## Сравнение с теорией\n\n")
        file.write("При увеличении размера в 10 раз для вставок ожидается рост ")
        file.write("примерно в 10 раз на отсортированных данных и в 100 раз ")
        file.write("на случайных и обратных. Для слияния модель O(n log n) ")
        file.write("даёт рост в 15 раз от 100 до 1 000 элементов ")
        file.write("и в 13,33 раза от 1 000 до 10 000.\n")

    return filename

if __name__ == "__main__":
    results = load_results()
    generate_report(results)
    print("Отчёт сохранён в report.md")