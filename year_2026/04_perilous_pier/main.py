# https://adventofcode.com/2026/day/4

from collections import defaultdict
from collections.abc import Iterable


def read_inputs(filepath) -> list[str]:
    with open(filepath) as file:
        return list(map(str.strip, file))


def min_instructions(barcodes: Iterable[str]):
    return sum(shortest_period_length(code) for code in barcodes)


def shortest_period_length(code: str) -> int:
    n = len(code)

    for size in range(1, n + 1):
        # This loop checks whether all substr of length ``size`` are equal
        # by checking that all first characters for each substring are the same
        # and so on for the second characters, third, ...

        char_per_indexes = defaultdict(set)
        for idx in range(n):
            if code[idx] == "?":  # skip wildcard
                continue
            char_per_indexes[idx % size].add(code[idx])

        if all(len(uniq) == 1 for uniq in char_per_indexes.values()):
            return size

    return n


def main(filepath):
    barcodes = read_inputs(filepath)
    print("Part 1:", min_instructions(barcodes))
    print("Part 2:", min_instructions(["".join(barcodes)]))
