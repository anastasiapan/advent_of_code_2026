import os
from math import factorial
from itertools import chain, combinations, product

INPUTS_PATH = os.environ["INPUTS_PATH"]
NUM_OPS_IN_A_SEQ = 3

with open(INPUTS_PATH + "/input_5.txt") as f:
    data = f.read().split(" ")


def replace(number: int, digit_to_replace: str, replacement: str) -> int:
    number_str = str(number)
    if digit_to_replace in number_str:
        return int(number_str.replace(digit_to_replace, replacement))

    return int(number_str)


def remove_rightmost_digit(number: int) -> int:
    if len(str(number)) == 1:
        return 0

    return int(str(number)[:-1])


def append_digit_to_the_right(number: int, new_digit: str) -> int:
    if number == 0:
        return int(new_digit)

    number_str = str(number)
    number_str += new_digit
    return int(number_str)

def do_operation(number: int, operation_str: str) -> int:
    operation = operation_str.strip("[]")
    if operation[0] == "*":
        return number * int(operation[1])
    elif operation[0] == "/":
        return number // int(operation[1])
    elif "->" in operation:
        return replace(
            number=number, digit_to_replace=operation[0], replacement=operation[3]
        )
    elif operation == "oct":
        return int(oct(number).strip("0o")) if number != 0 else 0
    elif operation == "bksp":
        return remove_rightmost_digit(number)
    else:
        return append_digit_to_the_right(number=number, new_digit=operation)


all_ops_combos = list(product(data, repeat=NUM_OPS_IN_A_SEQ))

results = []
for ops in all_ops_combos:
    op_number = 0
    for op in ops:
        op_number = do_operation(op_number, op)
    if op_number not in results:
        results.append(op_number)

print(sum(results))
