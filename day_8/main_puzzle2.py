from math import isqrt

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

def char_at(seed, p):
    seed_length = len(seed)
    while p >= seed_length:
        q = p - seed_length
        k = (isqrt(8 * q + 1) - 1) // 2
        j = q - k * (k + 1) // 2
        p = 2 * k - j

    return seed[p]

def main():
    with open(REAL_INPUT, "r") as file:
        lines = []
        for line in file:
            lines.append(line)

    seed = lines[0].strip().split("Seed:")[1].strip()
    pw_start = 100000000000000 + int(lines[1].strip().split("Password start:")[1]) - 1
    pw_length = int(lines[2].strip().split("Password length:")[1])

    answer = "".join(char_at(seed, p) for p in range(pw_start, pw_start + pw_length))

    print(f"Answer: {answer}")

if __name__ == "__main__":
    main()