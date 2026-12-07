import re

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"


def main():
    locations = {}
    instructions = []

    with open(REAL_INPUT, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            # Absolute coordinates: X is at 123,456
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

            # Relative coordinates: Y is +2,-8 from X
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

            # Midpoint: Z is between X and Y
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

    # Resolve instructions until SHOVEL is found.
    while "SHOVEL" not in locations:
        progress = False

        for instruction in instructions:
            instruction_type = instruction[0]
            name = instruction[1]

            # Already resolved this location.
            if name in locations:
                continue

            if instruction_type == "absolute":
                _, name, x, y = instruction

                locations[name] = (x, y)
                progress = True

            elif instruction_type == "relative":
                _, name, dx, dy, reference = instruction

                if reference not in locations:
                    continue

                x, y = locations[reference]

                locations[name] = (x + dx, y + dy)
                progress = True

            elif instruction_type == "between":
                _, name, first, second = instruction

                if first not in locations or second not in locations:
                    continue

                x1, y1 = locations[first]
                x2, y2 = locations[second]

                if (x1 + x2) % 2 != 0 or (y1 + y2) % 2 != 0:
                    raise ValueError(
                        f"{name} does not have integer coordinates"
                    )

                locations[name] = (
                    (x1 + x2) // 2,
                    (y1 + y2) // 2
                )

                progress = True

        # No instructions could be resolved this pass.
        if not progress:
            raise ValueError(
                "Could not resolve SHOVEL. "
                "There may be missing or circular dependencies."
            )

    print(f"SHOVEL coordinates: {locations['SHOVEL']}")


if __name__ == "__main__":
    main()
