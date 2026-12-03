from pathlib import Path

INPUT = Path(__file__).parent / "input"


def parse(text):
    return {
        (r, c)
        for r, line in enumerate(text.strip().splitlines())
        for c, ch in enumerate(line)
        if ch == "#"
    }


def part1(trees):
    counter = 0
    width = max(c for r, c in trees) + 1
    for r, c1 in trees:
        for d in range(1, width):
            if (r, c1 + d) in trees and (r + d, c1) in trees and (r + d, c1 + d) in trees:
                counter += 1
    return counter


def part2(trees):
    counter = 0

    for p1, p2 in trees:
        for q1, q2 in trees:
            dr = q1 - p1
            dc = q2 - p2
            if dr >= 0 and dc > 0:
                if (p1 + dc, p2 - dr) in trees and (p1 + dr + dc, p2 + dc - dr) in trees:
                    counter += 1

    return counter


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
