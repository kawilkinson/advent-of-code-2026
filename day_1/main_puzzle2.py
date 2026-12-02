
EXAMPLE_INPUT = "ids_example.txt"
REAL_INPUT = "ids.txt"

# def main():
#     with open(REAL_INPUT, "r") as file:
#         ids = {}
#         for id in file:
#             id = id.strip()
#             if id in ids:
#                 ids[id] += 1
#             else:
#                 ids[id] = 1

#     ids_reversed = {}
#     for id, count in ids.items():
#         if count in ids_reversed:
#             ids_reversed[count].append(id)
#         else:
#             ids_reversed[count] = [id]

#     least_common_3_ids = []
#     for count in sorted(ids_reversed.keys())[:3]:
#         least_common_3_ids.extend(ids_reversed[count])
#         if len(least_common_3_ids) > 3:
#             least_common_3_ids = least_common_3_ids[:3]
#             break

#     answer = 1
#     for id in least_common_3_ids:
#         answer *= int(id)

#     print(f"Answer: {answer}")

def main():
    with open(REAL_INPUT, "r") as file:
        ids = {}
        for id in file:
            id = id.strip()
            if id in ids:
                ids[id] += 1
            else:
                ids[id] = 1

    least_common_3_ids = sorted(ids.items(), key=lambda x: x[1])[:3]

    answer = 1
    for id, _ in least_common_3_ids:
        answer *= int(id)

    print(f"Answer: {answer}")

if __name__ == "__main__":
    main()
