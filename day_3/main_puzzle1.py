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

    trees_hashmap = {}
    for tree in trees:
        x, y = tree
        if x not in trees_hashmap:
            trees_hashmap[x] = []
        trees_hashmap[x].append(y)

    squares = 0
    for row, columns in trees_hashmap.items():
        for y1, y2 in itertools.combinations(sorted(columns), 2):
            length = y2 - y1
            if row + length < len(grid):
                if (row + length, y1) in trees and (row + length, y2) in trees:
                    squares += 1

    print(f"Answer: {squares}")
        
    
if __name__ == "__main__":
    main()