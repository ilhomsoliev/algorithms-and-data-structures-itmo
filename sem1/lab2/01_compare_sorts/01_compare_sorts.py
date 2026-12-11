from pathlib import Path
import random
import time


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


def insertion_sort(a):
    for i in range(1, len(a)):
        value = a[i]
        j = i - 1
        while j >= 0 and a[j] > value:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = value
    return a


task_dir = Path(__file__).resolve().parent
with (task_dir / "input.txt").open() as source:
    data = list(map(int, source.read().split()))
n = data[0]
numbers = data[1:n + 1]

results = []
for name, sort in (("MergeSort", merge_sort), ("InsertionSort", insertion_sort)):
    values = numbers.copy()
    start = time.perf_counter()
    sort(values)
    elapsed = time.perf_counter() - start
    results.append(f"{name}: {elapsed:.6f} с")

with (task_dir / "output.txt").open("w") as output:
    output.write(chr(10).join(results))
