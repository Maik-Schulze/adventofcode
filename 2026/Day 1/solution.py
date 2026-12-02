from pathlib import Path
import math

INPUT = Path(__file__).parent / "input"


def parse(text):
    data = [int(line) for line in text.strip().splitlines()]

    counts = {}

    for x in data:
        counts[x] = counts.get(x, 0) + 1

    return counts


def part1(counts):
    top3 = sorted(counts, key=counts.get, reverse=True)[:3]

    return math.prod(top3)


def part2(counts):
    bottom3 = sorted(counts, key=counts.get)[:3]

    return math.prod(bottom3)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
