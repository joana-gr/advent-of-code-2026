import argparse
import sys
from collections import Counter


COLORS = "roygbv"


def distance(program: str) -> int:
    position = 0
    for target in program:
        if target not in COLORS:
            raise ValueError(f"Unknown waypoint color: {target!r}")

        position += 1
        while COLORS[position % len(COLORS)] != target:
            position += 1

    return position


def greedy_distance(program: str) -> int:
    remaining = Counter(program)
    unknown_colors = remaining.keys() - set(COLORS)
    if unknown_colors:
        raise ValueError(f"Unknown waypoint colors: {sorted(unknown_colors)}")

    position = 0
    for _ in program:
        for steps in range(len(COLORS), 0, -1):
            target = COLORS[(position + steps) % len(COLORS)]
            if remaining[target]:
                remaining[target] -= 1
                position += steps
                break

    return position


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()

    program = sys.stdin.read().strip()
    solve = distance if args.part == 1 else greedy_distance
    print(solve(program))
