from pathlib import Path
import time


def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a


def last_digit(n):
    a, b = 0, 1
    for i in range(n % 60):
        a, b = b, (a + b) % 10
    return a


task_dir = Path(__file__).resolve().parent
with (task_dir / "input.txt").open() as source:
    fibonacci_n, last_digit_n = map(int, source.read().split())

results = []
for name, func, n in (
    ("Число Фибоначчи", fibonacci, fibonacci_n),
    ("Последняя цифра", last_digit, last_digit_n),
):
    start = time.perf_counter()
    for _ in range(10000):
        func(n)
    seconds = (time.perf_counter() - start) / 10000
    results.append(f"{name}, n = {n}: {seconds:.9f} с")

with (task_dir / "output.txt").open("w") as output:
    output.write(chr(10).join(results))
