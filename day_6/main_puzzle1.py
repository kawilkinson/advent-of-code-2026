from collections import deque
from math import isqrt


EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"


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

    distances_from_first = bfs(corners[0], adj_list)

    second_corner = min(
        corners[1:],
        key=lambda node: distances_from_first[node]
    )

    distances_from_second = bfs(second_corner, adj_list)

    grid = [[None] * size for _ in range(size)]

    for node in adj_list:
        d_a = distances_from_first[node]
        d_b = distances_from_second[node]

        row = (d_a + d_b - (size - 1)) // 2
        col = (d_a - d_b + (size - 1)) // 2

        if not (0 <= row < size and 0 <= col < size):
            raise ValueError(f"Invalid coordinates for node {node}")

        grid[row][col] = node

    middle = grid[size // 2][size // 2]

    print(f"Answer: {middle}")


if __name__ == "__main__":
    main()