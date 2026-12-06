import os
from itertools import product

INPUTS_PATH = os.environ["INPUTS_PATH"]
NUM_OPS_IN_A_SEQ = 3
LIMIT_OPS_IN_SEQ = False
MAX_RESULT_LENGTH = 4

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


def do_operation(number_in: int, operation_str: str) -> int:
    operation = operation_str.strip("[]")
    result = 0
    if operation[0] == "*":
        result = number_in * int(operation[1])
    elif operation[0] == "/":
        result = number_in // int(operation[1])
    elif "->" in operation:
        result = replace(
            number=number_in, digit_to_replace=operation[0], replacement=operation[3]
        )
    elif operation == "oct":
        result = int(oct(number_in)[2:])
    elif operation == "bksp":
        result = remove_rightmost_digit(number_in)
    else:
        result = append_digit_to_the_right(number=number_in, new_digit=operation)

    result_str = str(result)

    if len(result_str) > MAX_RESULT_LENGTH:
        result = number_in
    return result


if LIMIT_OPS_IN_SEQ:
    all_ops_combos = list(product(data, repeat=NUM_OPS_IN_A_SEQ))

    results = []
    for ops in all_ops_combos:
        op_number = 0
        for op in ops:
            op_number = do_operation(op_number, op)
        if op_number not in results:
            results.append(op_number)

else:
    results = [0]
    for number in results:
        for op in data:
            new_number = do_operation(number, op)
            if new_number not in results:
                results.append(new_number)

print(sum(results))
