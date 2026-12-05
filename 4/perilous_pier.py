import os
from copy import deepcopy

INPUTS_PATH =  os.environ["INPUTS_PATH"]

input = []

combine_in_one_barcode = True
with open(INPUTS_PATH + "/input_4.txt") as f:
    data = f.read().splitlines()

if combine_in_one_barcode:
    data = ["".join(data)]

wild_card = "?"


def smallest_sequence(barcode: str) -> int:
    letters = []
    for position in range(len(barcode)):
        if barcode[position] != wild_card:
            letters.append((position, barcode[position]))

    min_num_letters = max(1, len(set(barcode) - {wild_card}))
    while True:
        is_length_invalid = False
        attempting_slots = {}
        for position, letter in letters:
            slot = position % min_num_letters
            if slot in attempting_slots and attempting_slots[slot] != letter:
                is_length_invalid = True
                break
            attempting_slots[slot] = letter
        if not is_length_invalid:
            return min_num_letters
        min_num_letters += 1


num_instructions = 0
for barcode in data:
    num_instructions += smallest_sequence(barcode)

print("RESULT")
print(num_instructions)
