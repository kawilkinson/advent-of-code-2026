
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

    waypoints_count = {}
    for instruction in full_instructions:
        if instruction in waypoints_count:
            waypoints_count[instruction] += 1
        else:
            waypoints_count[instruction] = 1

    rearranged_instructions = []
    curr_pos = "r"
    while sum(waypoints_count.values()) > 0:
        best_instruction = ""
        best_distance = 0

        for instruction, count in waypoints_count.items():
            if count == 0:
                continue

            curr = waypoints[curr_pos]
            target = waypoints[instruction]

            distance = (target - curr - 1) % base_distance + 1

            if distance > best_distance:
                best_distance = distance
                best_instruction = instruction

        rearranged_instructions.append(best_instruction)
        waypoints_count[best_instruction] -= 1
        curr_pos = best_instruction

    answer = 0
    curr_pos = "r"
    for instruction in rearranged_instructions:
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