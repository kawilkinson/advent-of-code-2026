
import re
from collections import defaultdict, deque
from sympy import Matrix, symbols, linsolve


REAL_INPUT = "real_input.txt"
TARGET = "X"


def parse_instructions():
    instructions = []

    with open(REAL_INPUT, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            match = re.fullmatch(
                r"([A-Z]+) is at (-?\d+),(-?\d+)",
                line
            )

            if match:
                name, x, y = match.groups()
                instructions.append(
                    ("absolute", name, int(x), int(y))
                )
                continue

            match = re.fullmatch(
                r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",
                line
            )

            if match:
                name, dx, dy, reference = match.groups()
                instructions.append(
                    ("relative", name, int(dx), int(dy), reference)
                )
                continue

            match = re.fullmatch(
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
                line
            )

            if match:
                name, first, second = match.groups()
                instructions.append(
                    ("between", name, first, second)
                )
                continue

            raise ValueError(f"Could not parse instruction: {line}")

    return instructions


def get_target_component(instructions, target):
    # Build a graph connecting every location involved
    # in the same instruction.
    graph = defaultdict(set)

    for instruction in instructions:
        instruction_type = instruction[0]
        name = instruction[1]

        if instruction_type == "absolute":
            continue
        elif instruction_type == "relative":
            references = [instruction[4]]
        else:
            references = [instruction[2], instruction[3]]

        for reference in references:
            graph[name].add(reference)
            graph[reference].add(name)

    # Find every location connected to the target.
    component = {target}
    queue = deque([target])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in component:
                component.add(neighbor)
                queue.append(neighbor)

    return component


def build_equation(instruction, coordinate):
    instruction_type = instruction[0]
    name = instruction[1]

    coefficients = defaultdict(int)

    if instruction_type == "absolute":
        _, name, x, y = instruction
        coefficients[name] = 1
        result = x if coordinate == "x" else y

    elif instruction_type == "relative":
        _, name, dx, dy, reference = instruction
        coefficients[name] += 1
        coefficients[reference] -= 1
        result = dx if coordinate == "x" else dy

    else:
        _, name, first, second = instruction
        coefficients[name] += 2
        coefficients[first] -= 1
        coefficients[second] -= 1
        result = 0

    return coefficients, result


def solve_coordinate(instructions, locations, coordinate):
    variables = symbols(f"v0:{len(locations)}")
    location_indices = {
        name: index for index, name in enumerate(locations)
    }

    rows = []
    results = []

    for instruction in instructions:
        coefficients, result = build_equation(
            instruction, coordinate
        )

        row = [0] * len(locations)

        for name, coefficient in coefficients.items():
            row[location_indices[name]] += coefficient

        rows.append(row)
        results.append(result)

    matrix = Matrix(rows)
    result_matrix = Matrix(results)

    solutions = linsolve(
        (matrix, result_matrix),
        variables
    )

    if not solutions:
        raise ValueError(
            f"No consistent solution for {coordinate} coordinates"
        )

    solution = next(iter(solutions))

    return dict(zip(locations, solution))


def main():
    instructions = parse_instructions()

    # Only solve the connected component containing X.
    component = get_target_component(instructions, TARGET)

    relevant_instructions = [
        instruction
        for instruction in instructions
        if instruction[1] in component
    ]

    locations = sorted(component)
    location_indices = {
        name: index for index, name in enumerate(locations)
    }

    # Solve X and Y coordinates independently.
    x_coordinates = solve_coordinate(
        relevant_instructions, locations, "x"
    )

    y_coordinates = solve_coordinate(
        relevant_instructions, locations, "y"
    )

    x = x_coordinates[TARGET]
    y = y_coordinates[TARGET]

    if x.free_symbols or y.free_symbols:
        raise ValueError(
            "X's coordinates are not uniquely determined"
        )

    print(f"{TARGET} coordinates: ({x}, {y})")


if __name__ == "__main__":
    main()
