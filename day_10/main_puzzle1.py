from collections import deque
from functools import lru_cache
from math import prod

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"
INF = float("inf")


def bfs(grid, start):
    """Distance from start to every reachable open tile."""
    height = len(grid)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < height and 0 <= nc < len(grid[nr])
                    and grid[nr][nc] != "#" and (nr, nc) not in dist):
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


def solve_region(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]

    # cost[i][j] = shortest path from robot i to shelter j
    cost = []
    for robot in robots:
        dist = bfs(grid, robot)
        cost.append([dist.get(s, INF) for s in shelters])

    # best(i, used) = cheapest way to house robots i.. given shelters in `used` are taken
    @lru_cache(maxsize=None)
    def best(i, used):
        if i == len(robots):
            return 0
        result = INF
        for j in range(len(shelters)):
            if not used & (1 << j):
                result = min(result, cost[i][j] + best(i + 1, used | (1 << j)))
        return result

    return best(0, 0)


def main():
    with open(REAL_INPUT) as f:
        regions = [block.splitlines() for block in f.read().strip().split("\n\n")]
    answers = [solve_region(region) for region in regions]
    print("Per region:", answers)
    print(f"Answer: {prod(answers)}")


if __name__ == "__main__":
    main()