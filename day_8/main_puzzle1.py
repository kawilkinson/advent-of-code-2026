EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

def main():
    with open(REAL_INPUT, "r") as file:
        lines = []
        for line in file:
            lines.append(line)

    seed = lines[0].strip().split("Seed:")[1].strip()
    pw_start = int(lines[1].strip().split("Password start:")[1]) - 1
    pw_length = int(lines[2].strip().split("Password length:")[1])

    i = 0
    seed_length = 1
    while len(seed) < pw_start + pw_length:
        seed += "".join(reversed(seed[i:i + seed_length]))
        i += 1
        seed_length += 1

    answer = seed[pw_start:pw_start + pw_length]
    print(f"Answer: {answer}")

if __name__ == "__main__":
    main()