from pathlib import Path
with open(Path(__file__).resolve().with_name('input.txt')) as file:
    n = int(file.read())

a, b = 0, 1
for i in range(n % 60):
    a, b = b, (a + b) % 10

with open(Path(__file__).resolve().with_name('output.txt'), 'w') as file:
    file.write(str(a))
