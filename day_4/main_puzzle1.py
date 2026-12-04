

EXAMPLE_INPUT = "example_input.txt"
REAL_INPUT = "real_input.txt"


def min_instructions(barcode):
    for p in range(1, len(barcode)):
        if period_works(barcode, p):
            return p

    return len(barcode)


def period_works(barcode, p):
    slot_color = {}
    for i, color in enumerate(barcode):
        if color == "?":
            continue

        slot = i % p
        if slot in slot_color and slot_color[slot] != color:
            return False
        
        slot_color[slot] = color

    return True


def main():
    barcodes = ""
    with open(REAL_INPUT, "r") as file:
        barcodes = [line.strip() for line in file if line.strip()]

    answer = 0
    for barcode in barcodes:
        answer += min_instructions(barcode)       

    print(f"Answer: {answer}")


if __name__ == "__main__":
    main()
