import itertools
from collections import deque

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"


def append_button(curr_val: str, a_val: str) -> str:
    if curr_val == "0":
        return a_val
    else:
        return curr_val + a_val


def multiply_button(curr_val: str, a_val: str) -> str:
    curr_val_int = int(curr_val)
    a_val_int = int(a_val)
    return str(curr_val_int * a_val_int)


def divide_button(curr_val: str, a_val: str) -> str:
    curr_val_int = int(curr_val)
    a_val_int = int(a_val)
    return str(curr_val_int // a_val_int)


def replace_button(curr_val: str, a_val: str, b_val: str) -> str:
    new_val = ""
    for num in curr_val:
        if num == a_val:
            new_val += b_val
        else:
            new_val += num
    return new_val


def octal_button(curr_val: str) -> str:
    curr_val_int = int(curr_val)
    return oct(curr_val_int)[2:]


def bksp_button(curr_val: str) -> str:
    if len(curr_val) == 1:
        return "0"
    else:
        return curr_val[:-1]


def press_button(curr_val: str, button: str) -> str:
    button = button[1:-1]

    if button.startswith("*"):
        new_val = multiply_button(curr_val, button[1:])
    elif button.startswith("/"):
        new_val = divide_button(curr_val, button[1:])
    elif "->" in button:
        a_val, b_val = button.split("->")
        new_val = replace_button(curr_val, a_val, b_val)
    elif button == "oct":
        new_val = octal_button(curr_val)
    elif button == "bksp":
        new_val = bksp_button(curr_val)
    else:
        new_val = append_button(curr_val, button)

    if len(new_val) > 4:
        return curr_val
    
    return new_val

def main():
    with open(REAL_INPUT, "r") as file:
        buttons = file.read().split()

    visited = {"0"}
    queue = deque(["0"])

    while queue:
        curr_val = queue.popleft()

        for button in buttons:
            new_val = press_button(curr_val, button)

            if new_val not in visited:
                visited.add(new_val)
                queue.append(new_val)

    answer = sum({int(val) for val in visited})

    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()