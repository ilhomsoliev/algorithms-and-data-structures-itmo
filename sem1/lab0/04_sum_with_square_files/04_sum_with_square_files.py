from pathlib import Path
with open(Path(__file__).resolve().with_name('input.txt')) as file:
    a, b = map(int, file.read().split())

with open(Path(__file__).resolve().with_name('output.txt'), 'w') as file:
    file.write(str(a + b ** 2))
