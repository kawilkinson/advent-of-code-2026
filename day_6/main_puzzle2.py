from collections import deque
from math import isqrt

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

TARGET_COORDS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def bfs(start, adj_list):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in adj_list[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def transform(row, col, size, orientation):
    last = size - 1

    transformations = [
        (row, col),
        (row, last - col),
        (last - row, col),
        (last - row, last - col),
        (col, row),
        (col, last - row),
        (last - col, row),
        (last - col, last - row),
    ]

    return transformations[orientation]


def main():
    adj_list = {}

    with open(REAL_INPUT, "r") as file:
        for line in file:
            if not line.strip():
                continue

            source, destinations = line.strip().split("-")
            source = int(source)

            adj_list.setdefault(source, set())

            for destination in destinations.split(","):
                destination = int(destination)

                adj_list[source].add(destination)
                adj_list.setdefault(destination, set()).add(source)

    size = isqrt(len(adj_list))

    if size * size != len(adj_list):
        raise ValueError("Grid is not square")

    corners = [
        node for node, neighbors in adj_list.items()
        if len(neighbors) == 2
    ]

    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, found {len(corners)}")

    distances_a = bfs(corners[0], adj_list)

    corner_b = min(
        corners[1:],
        key=lambda node: distances_a[node]
    )

    distances_b = bfs(corner_b, adj_list)

    positions = {}

    for node in adj_list:
        d_a = distances_a[node]
        d_b = distances_b[node]

        row = (d_a + d_b - (size - 1)) // 2
        col = (d_a - d_b + (size - 1)) // 2

        positions[node] = (row, col)

    for orientation in range(8):
        transformed = {
            node: transform(row, col, size, orientation)
            for node, (row, col) in positions.items()
        }

        row_1, col_1 = transformed[1]
        target_x, target_y = TARGET_COORDS[1]

        offset_x = target_x - row_1
        offset_y = target_y - col_1

        matches = True

        for node, (target_x, target_y) in TARGET_COORDS.items():
            row, col = transformed[node]

            actual_x = row + offset_x
            actual_y = col + offset_y

            if (actual_x, actual_y) != (target_x, target_y):
                matches = False
                break

        if matches:
            row, col = transformed[2026]

            answer = (
                row + offset_x,
                col + offset_y
            )

            print(f"Light 2026 coordinates: {answer}")
            return

    raise ValueError("Could not find a matching orientation")


if __name__ == "__main__":
    main()