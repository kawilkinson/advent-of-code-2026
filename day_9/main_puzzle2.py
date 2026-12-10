EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
# which directions each tile connects to (dr, dc)
TILE_DIRS = {
    "|": {(-1, 0), (1, 0)}, "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},  "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)}, "J": {(-1, 0), (0, -1)},
}
DIRS_TILE = {frozenset(d): t for t, d in TILE_DIRS.items()}

UNKNOWN, OFF, ON = -1, 0, 1


class Solver:
    def __init__(self, grid):
        self.grid = grid
        self.h, self.w = len(grid), len(grid[0])
        # every non-# square is a "cell" that must sit on the loop
        self.cells = [(r, c) for r in range(self.h) for c in range(self.w) if grid[r][c] != "#"]
        self.cell_id = {rc: i for i, rc in enumerate(self.cells)}
        self.total = len(self.cells)
        n = self.total

        # an "edge" is a possible connection between two neighboring cells
        self.edge_ends = []            # edge -> (cell a, cell b)
        self.cell_edges = [[] for _ in range(n)]
        self.edge_between = {}
        for (r, c), a in self.cell_id.items():
            for dr, dc in ((0, 1), (1, 0)):
                b = self.cell_id.get((r + dr, c + dc))
                if b is not None:
                    e = len(self.edge_ends)
                    self.edge_ends.append((a, b))
                    self.cell_edges[a].append(e)
                    self.cell_edges[b].append(e)
                    self.edge_between[(a, b)] = self.edge_between[(b, a)] = e

        self.state = [UNKNOWN] * len(self.edge_ends)
        self.on_count = [0] * n                       # connections chosen per cell
        self.unknown_count = [len(es) for es in self.cell_edges]
        # path tracking: for a chain's endpoint, the other endpoint and chain size
        self.chain_end = list(range(n))
        self.chain_len = [1] * n
        self.trail = []        # for undoing changes when backtracking
        self.queue = []
        self.closed = False

    def _set(self, lst, i, v):
        self.trail.append((lst, i, lst[i]))
        lst[i] = v

    def set_edge(self, e, v):
        """Fix one connection on or off. Returns False on contradiction."""
        if self.state[e] != UNKNOWN:
            return self.state[e] == v
        a, b = self.edge_ends[e]
        ea = eb = None
        if v == ON:
            ea, eb = self.chain_end[a], self.chain_end[b]
            if ea == b:   # a and b are the two ends of the same chain -> closes a loop
                if self.chain_len[a] != self.total:
                    return False          # loop that misses some tiles
                self._set_flag_closed()
            else:
                new_len = self.chain_len[a] + self.chain_len[b]
                self._set(self.chain_end, ea, eb)
                self._set(self.chain_end, eb, ea)
                self._set(self.chain_len, ea, new_len)
                self._set(self.chain_len, eb, new_len)
        self._set(self.state, e, v)
        for x in (a, b):
            self._set(self.unknown_count, x, self.unknown_count[x] - 1)
            if v == ON:
                self._set(self.on_count, x, self.on_count[x] + 1)
            self.queue.append(x)
        if v == ON and not self.closed:
            # the two ends of the merged chain must not be joined early:
            # that would close a loop that skips some tiles
            if self.chain_len[ea] < self.total:
                cross = self.edge_between.get((ea, eb))
                if cross is not None and self.state[cross] == UNKNOWN:
                    self.queue.append(("off", cross))
        return True

    def _set_flag_closed(self):
        self.trail.append((self, "closed", self.closed))
        self.closed = True

    def propagate(self):
        while self.queue:
            item = self.queue.pop()
            if isinstance(item, tuple):
                if not self.set_edge(item[1], OFF):
                    return False
                continue
            x = item
            on, unk = self.on_count[x], self.unknown_count[x]
            if on > 2 or on + unk < 2:
                return False
            if unk == 0:
                continue
            if on == 2:            # already has its two connections
                fill = OFF
            elif on + unk == 2:    # every remaining option is needed
                fill = ON
            else:
                continue
            for e in self.cell_edges[x]:
                if self.state[e] == UNKNOWN and not self.set_edge(e, fill):
                    return False
        return True

    def undo(self, mark):
        while len(self.trail) > mark:
            obj, i, old = self.trail.pop()
            if i == "closed":
                obj.closed = old
            else:
                obj[i] = old
        self.queue.clear()

    def pick_edge(self):
        # branch at a cell that already has one connection and the fewest choices
        best, best_unk = None, 99
        for x in range(self.total):
            if self.on_count[x] == 1 and 0 < self.unknown_count[x] < best_unk:
                best, best_unk = x, self.unknown_count[x]
                if best_unk == 2:
                    break
        if best is None:
            for x in range(self.total):
                if self.unknown_count[x] > 0:
                    best = x
                    break
        if best is None:
            return None
        return next(e for e in self.cell_edges[best] if self.state[e] == UNKNOWN)

    def solve(self):
        # iterative depth-first search with undo trail
        stack = []
        ok = self.propagate()
        while True:
            if ok:
                e = self.pick_edge()
                if e is None:
                    if self.closed:
                        return True
                    ok = False
                else:
                    stack.append((len(self.trail), e))
                    ok = self.set_edge(e, ON) and self.propagate()
                    continue
            # backtrack: retry the most recent choice with the edge OFF
            while stack:
                mark, e = stack.pop()
                if e is None:
                    continue
                self.undo(mark)
                stack.append((mark, None))  # second branch: nothing left to try after it
                ok = self.set_edge(e, OFF) and self.propagate()
                break
            else:
                return False

    def initial_constraints(self):
        for (r, c), a in self.cell_id.items():
            tile = self.grid[r][c]
            if tile == ".":
                continue
            dirs = TILE_DIRS[tile]
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                b = self.cell_id.get((r + dr, c + dc))
                wants = (dr, dc) in dirs
                if b is None:
                    if wants:
                        return False
                    continue
                if not self.set_edge(self.edge_between[(a, b)], ON if wants else OFF):
                    return False
        for x in range(self.total):
            self.queue.append(x)
        return True

    def to_grid(self):
        out = [row[:] for row in self.grid]
        for (r, c), a in self.cell_id.items():
            dirs = set()
            for e in self.cell_edges[a]:
                if self.state[e] == ON:
                    o = self.edge_ends[e][0] if self.edge_ends[e][1] == a else self.edge_ends[e][1]
                    orow, ocol = self.cells[o]
                    dirs.add((orow - r, ocol - c))
            out[r][c] = DIRS_TILE[frozenset(dirs)]
        return out


def count_grid(grid):
    total = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] in TIMES:
                total += TIMES[grid[row][col]] * (1 + row + 1000 * col)
    return total


def main():
    with open(REAL_INPUT, "r") as f:
        grid = [list(line.strip()) for line in f if line.strip()]
    solver = Solver(grid)
    if not (solver.initial_constraints() and solver.solve()):
        print("No single closed loop exists")
        return
    solved = solver.to_grid()
    print(f"Answer: {count_grid(solved)}")


if __name__ == "__main__":
    main()