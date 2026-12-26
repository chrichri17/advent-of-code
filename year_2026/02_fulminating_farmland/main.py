# https://adventofcode.com/2026/day/2


from collections.abc import Iterable
from itertools import cycle

WAYPOINTS = "roygbv"

def read_inputs(filepath) -> Iterable[str]:
    with open(filepath) as file:
        return file.readline().strip()


## Note: we can do this using modulo
def next_waypoint(ring: cycle[str], char: str) -> int:
    dist = 0
    while True:
        dist += 1
        if next(ring) == char:
            return dist


def run(program: Iterable[str]):
    ring = cycle(WAYPOINTS)
    next(ring) # advance to red waypoint

    dist = 0
    for instruction in program:
        dist += next_waypoint(ring, instruction)

    return dist


def rearrange(program: Iterable[str]) -> Iterable[str]:
    weight = {"r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1}
    return sorted(program, key=lambda x: weight[x], reverse=True)


def main(filepath):
    program = read_inputs(filepath)
    print("Part 1:", run(program))
    print("Part 2:", run(rearrange(program)))
