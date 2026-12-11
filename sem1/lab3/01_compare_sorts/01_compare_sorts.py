from pathlib import Path
import random
import time


def quick_sort(a, three_parts, randomized=True):
    parts = [(0, len(a) - 1)]

    while parts:
        left, right = parts.pop()
        if left >= right:
            continue

        pivot_index = random.randint(left, right) if randomized else right

        if three_parts:
            pivot = a[pivot_index]
            smaller = left
            current = left
            greater = right

            while current <= greater:
                if a[current] < pivot:
                    a[smaller], a[current] = a[current], a[smaller]
                    smaller += 1
                    current += 1
                elif a[current] > pivot:
                    a[current], a[greater] = a[greater], a[current]
                    greater -= 1
                else:
                    current += 1

            parts.append((left, smaller - 1))
            parts.append((greater + 1, right))
        else:
            a[pivot_index], a[right] = a[right], a[pivot_index]
            pivot = a[right]
            border = left

            for i in range(left, right):
                if a[i] <= pivot:
                    a[border], a[i] = a[i], a[border]
                    border += 1

            a[border], a[right] = a[right], a[border]
            parts.append((left, border - 1))
            parts.append((border + 1, right))

    return a


def merge_sort(a):
    if len(a) <= 1:
        return a

    middle = len(a) // 2
    left = merge_sort(a[:middle])
    right = merge_sort(a[middle:])
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result



task_dir = Path(__file__).resolve().parent
with (task_dir / "input.txt").open() as source:
    data = list(map(int, source.read().split()))
n = data[0]
numbers = data[1:n + 1]

results = [f"n={n}"]
for title, method in (
    ("Обычный QuickSort", lambda values: quick_sort(values, False, False)),
    ("Случайный QuickSort", lambda values: quick_sort(values, False)),
    ("QuickSort с тремя частями", lambda values: quick_sort(values, True)),
    ("MergeSort", merge_sort),
):
    values = numbers.copy()
    start = time.perf_counter()
    method(values)
    elapsed = time.perf_counter() - start
    results.append(f"{title}: {elapsed:.6f} с")

with (task_dir / "output.txt").open("w") as output:
    output.write(chr(10).join(results))
