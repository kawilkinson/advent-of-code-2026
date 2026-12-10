import heapq
from collections import deque
from math import prod

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))  # U, D, L, R


def solve_region(grid):
    height = len(grid)
    open_cells = [(r, c) for r in range(height) for c in range(len(grid[r])) if grid[r][c] != "#"]
    index = {cell: i for i, cell in enumerate(open_cells)}

    # step[d][i] = where a robot on cell i ends up after instruction d
    # (it stays put if a crystal is in the way)
    step = []
    for dr, dc in MOVES:
        row = []
        for r, c in open_cells:
            target = index.get((r + dr, c + dc))
            row.append(target if target is not None else index[(r, c)])
        step.append(row)

    is_shelter = [grid[r][c] == "S" for r, c in open_cells]
    start = tuple(sorted(index[(r, c)] for r, c in open_cells if grid[r][c] == "@"))

    # to_shelter[i] = fewest moves from cell i to the nearest shelter (one robot alone)
    to_shelter = [None] * len(open_cells)
    queue = deque()
    for i, s in enumerate(is_shelter):
        if s:
            to_shelter[i] = 0
            queue.append(i)
    while queue:
        i = queue.popleft()
        for d in range(4):
            j = step[d][i]
            if to_shelter[j] is None:
                to_shelter[j] = to_shelter[i] + 1
                queue.append(j)

    def estimate(state):
        # each instruction moves a robot at most one tile, so we need at least
        # as many instructions as the robot that is farthest from any shelter
        return max(to_shelter[p] for p in state)

    # A* search over the positions of ALL robots at once
    best = {start: 0}
    heap = [(estimate(start), 0, start)]
    while heap:
        _, moves_so_far, state = heapq.heappop(heap)
        if moves_so_far > best[state]:
            continue
        if all(is_shelter[p] for p in state):
            return moves_so_far
        for d in range(4):
            new_state = tuple(sorted(step[d][p] for p in state))
            if len(set(new_state)) < len(new_state):
                continue  # two robots would share a tile
            new_moves = moves_so_far + 1
            if new_moves < best.get(new_state, float("inf")):
                best[new_state] = new_moves
                heapq.heappush(heap, (new_moves + estimate(new_state), new_moves, new_state))
    return None


def main():
    with open(REAL_INPUT, "r") as f:
        regions = [block.splitlines() for block in f.read().strip().split("\n\n")]
    answers = [solve_region(region) for region in regions]
    print("Per region:", answers)
    print(f"Answer: {prod(answers)}")


if __name__ == "__main__":
    main()