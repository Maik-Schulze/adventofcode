from pathlib import Path

INPUT = Path(__file__).parent / "input"


def parse(text):
    return text.strip()

def part1(data):
    distance = 0
    position = 0

    for p in data:
        target = "roygbv".index(p)
        distance += ((target - position - 1) % 6) + 1
        position = target
    return distance


def part2(data):
    sorted_data = sorted(data, key="rvbgyo".index)

    return part1(sorted_data)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
