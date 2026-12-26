# https://adventofcode.com/2026/day/1


from collections import Counter


def read_inputs(filepath) -> list[int]:
    with open(filepath) as file:
        return [int(n) for n in file]


def top_3_ids(container_ids: list[int], less_common=True):
    items = sorted(
        [(c, n) for n, c in Counter(container_ids).items()],
        reverse=less_common,
    )
    a, b, c, *_ = items
    return a[1] * b[1] * c[1]


def main(filepath):
    container_ids = read_inputs(filepath)
    print("Part 1:", top_3_ids(container_ids, less_common=False))
    print("Part 2:", top_3_ids(container_ids, less_common=True))
