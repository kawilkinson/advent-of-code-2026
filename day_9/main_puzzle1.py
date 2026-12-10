EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

# direction -> (row step, col step, neighbor tiles that connect BACK toward us)
DIRECTIONS = {
    "up":    (-1, 0, "|F7"),
    "down":  (1, 0, "|LJ"),
    "left":  (0, -1, "-FL"),
    "right": (0, 1, "-7J"),
}

# which tile connects to exactly which pair of directions
SHAPES = {
    frozenset({"up", "down"}): "|",
    frozenset({"left", "right"}): "-",
    frozenset({"down", "right"}): "F",
    frozenset({"down", "left"}): "7",
    frozenset({"up", "right"}): "L",
    frozenset({"up", "left"}): "J",
}

TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def traverse_grid(grid):
    changed_tiles = 0
    height = len(grid)
    width = len(grid[0])
    for row in range(height):
        for col in range(width):
            if grid[row][col] != ".":
                continue

            must_connect = set()    # neighbor points at us
            cannot_connect = set()  # edge, obstruction, or trace pointing away
            for direction, (dr, dc, connects_back) in DIRECTIONS.items():
                r, c = row + dr, col + dc
                if not (0 <= r < height and 0 <= c < width):
                    cannot_connect.add(direction)
                    continue
                neighbor = grid[r][c]
                if neighbor == ".":
                    continue  # unknown, no information yet
                if neighbor in connects_back:
                    must_connect.add(direction)
                else:
                    cannot_connect.add(direction)

            connections = None
            if len(must_connect) == 2:
                connections = must_connect
            elif len(cannot_connect) == 2:
                connections = set(DIRECTIONS) - cannot_connect

            if connections is not None:
                grid[row][col] = SHAPES[frozenset(connections)]
                changed_tiles += 1

    return changed_tiles


def count_grid(grid):
    total_microseconds = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            tile = grid[row][col]
            if tile in TIMES:
                factor = 1 + row + 1000 * col
                total_microseconds += TIMES[tile] * factor
    return total_microseconds


def main():
    with open(EXAMPLE_INPUT, "r") as file:
        grid = [list(line.strip()) for line in file if line.strip()]

    while traverse_grid(grid) > 0:
        pass

    print(f"Answer: {count_grid(grid)}")


if __name__ == "__main__":
    main()