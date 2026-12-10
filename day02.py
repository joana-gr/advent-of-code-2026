import sys


def distance(program: str) -> int:
    colors = "roygbv"
    position = 0
    for target in program:
        if target not in colors:
            raise ValueError(f"Unknown waypoint color: {target!r}")

        position += 1
        while colors[position % len(colors)] != target:
            position += 1

    return position


if __name__ == "__main__":
    print(distance(sys.stdin.read().strip()))
