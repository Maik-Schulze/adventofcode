from pathlib import Path

INPUT = Path(__file__).parent / "input"


def parse(text):
    return text.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
