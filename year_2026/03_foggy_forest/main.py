# https://adventofcode.com/2026/day/3

Point = tuple[int, int]

# TreeMap contains the coordinates of all the trees.
TreeMap = set[Point]

# A Square is defined by its corners
Square = tuple[Point, Point, Point, Point]


def read_inputs(filepath) -> tuple[int, int, TreeMap]:
    with open(filepath) as file:
        grid = list(map(str.strip, file))
        N, M = len(grid), len(grid[0])
        trees = {
            (x, y)
            for x, line in enumerate(grid)
            for y, char in enumerate(line)
            if char == "#"
        }
        return N, M, trees


def count_squares(trees: TreeMap, n: int, m: int) -> tuple[int, int]:
    axis_aligned_squares = all_squares = 0

    for x, y in trees:
        max_size = min(n - x, m)
        for size in range(1, max_size):
            a, t = count_tree_squares(trees, (x, y), size)
            axis_aligned_squares += a
            all_squares += t

    return axis_aligned_squares, all_squares


def count_tree_squares(
    trees: TreeMap, tree: Point, size: int
) -> tuple[int, int]:
    x, y = tree
    axis_aligned_squares = all_squares = 0

    for d in range(size):
        square: Square = (
            (x, y),  # we can skip this to remove one unnecessary check
            (x + d, y + size - d),
            (x + size, y + size - 2 * d),
            (x + size - d, y - d),
        )
        if all(p in trees for p in square):
            all_squares += 1
            axis_aligned_squares += d == 0

    return axis_aligned_squares, all_squares


def main(filepath):
    N, M, trees = read_inputs(filepath)
    axis_aligned_squares, all_squares = count_squares(trees, N, M)

    print("Part 1:", axis_aligned_squares)
    print("Part 2:", all_squares)
