import itertools


EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"


def main():
    grid = []
    with open(REAL_INPUT, "r") as file:
        for line in file:
            grid.append(list(line.strip()))

    trees = set()
    for x in range(len(grid)):
        for y in range(len(grid[x])):
            if grid[x][y] == "#":
                trees.add((x, y))

    squares = set()

    for tree1, tree2 in itertools.combinations(trees, 2):
        x1, y1 = tree1
        x2, y2 = tree2

        dx = x2 - x1
        dy = y2 - y1

        # Rotate the vector 90 degrees clockwise
        rotated_dx = -dy
        rotated_dy = dx

        corner3 = (x1 + rotated_dx, y1 + rotated_dy)
        corner4 = (x2 + rotated_dx, y2 + rotated_dy)

        if corner3 in trees and corner4 in trees:
            square = tuple(sorted((tree1, tree2, corner3, corner4)))
            squares.add(square)

        # Rotate the vector 90 degrees counterclockwise
        rotated_dx = dy
        rotated_dy = -dx

        corner3 = (x1 + rotated_dx, y1 + rotated_dy)
        corner4 = (x2 + rotated_dx, y2 + rotated_dy)

        if corner3 in trees and corner4 in trees:
            square = tuple(sorted((tree1, tree2, corner3, corner4)))
            squares.add(square)

    print(f"Answer: {len(squares)}")


if __name__ == "__main__":
    main()
