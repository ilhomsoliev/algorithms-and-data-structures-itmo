from pathlib import Path
votes = {}

with open(Path(__file__).resolve().with_name('input.txt')) as source:
    for line in source:
        name, count = line.split()
        votes[name] = votes.get(name, 0) + int(count)

with open(Path(__file__).resolve().with_name('output.txt'), 'w') as output:
    for name in sorted(votes):
        output.write(f'{name} {votes[name]}\n')
