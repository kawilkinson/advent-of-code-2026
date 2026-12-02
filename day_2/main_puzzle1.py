
EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"

def main():
    waypoints = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    }

    base_distance = 6

    full_instructions = ""
    with open(REAL_INPUT, "r") as file:
        for line in file:
            full_instructions = line.strip()

    answer = 0
    curr_pos = "r"
    for instruction in full_instructions:
        curr = waypoints[curr_pos]
        target = waypoints[instruction]
        if target <= curr:
            answer += (target - curr - 1) % base_distance + 1
        else:
            answer += target - curr
        curr_pos = instruction
    
    print(answer)

if __name__ == "__main__":
    main()