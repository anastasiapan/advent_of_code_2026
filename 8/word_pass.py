import os

INPUTS_PATH = os.environ["INPUTS_PATH"]
OFFSET = 100000000000000

with open(INPUTS_PATH + "/input_8.txt") as f:
    data = f.read().splitlines()


def get_seed(data: list[str]) -> str:
    return data[0].split(" ")[1]


def get_password_start(data: list[str], offset: int = 0) -> int:
    return int(data[1].split(" ")[2]) + offset


def get_password_length(data: list[str]) -> int:
    return int(data[2].split(" ")[2])


def find_step(seed, position):
    step = 0
    step_start = len(seed)
    while step_start + (step + 1) <= position:
        step_start += step + 1
        step += 1

    return step, step_start


def find_password(data: list[str], apply_offset: bool = False):
    seed = get_seed(data)
    start = (
        get_password_start(data)
        if not apply_offset
        else get_password_start(data, OFFSET)
    )
    l = get_password_length(data)

    password = ""
    for i in range(l):
        position = start - 1 + i
        while position >= len(seed):
            step, step_start = find_step(seed, position)
            offset_in_step = position - step_start
            position = 2 * step - offset_in_step

        password += seed[position]

    return password


password = find_password(data)

print("Password is: ")
print(password)

password = find_password(data, True)

print("Password with offset is: ")
print(password)
