import itertools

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
        return multiply_button(curr_val, button[1:])
    elif button.startswith("/"):
        return divide_button(curr_val, button[1:])
    elif "->" in button:
        a_val, b_val = button.split("->")
        return replace_button(curr_val, a_val, b_val)
    elif button == "oct":
        return octal_button(curr_val)
    elif button == "bksp":
        return bksp_button(curr_val)
    else:
        return append_button(curr_val, button)


def main():
    with open(REAL_INPUT, "r") as file:
        buttons = file.read().split()

    results = {0}

    for i in range(1, 4):
        for combination in itertools.product(buttons, repeat=i):
            curr_val = "0"

            for button in combination:
                curr_val = press_button(curr_val, button)

            results.add(int(curr_val))

    answer = sum(results)

    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()