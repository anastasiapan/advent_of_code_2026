import os

INPUTS_PATH = os.environ["INPUTS_PATH"]

with open(INPUTS_PATH + "/input_8.txt") as f:
    data = f.read().splitlines()


def get_seed(data: list[str]) -> str:
    return data[0].split(" ")[1]


def get_password_start(data: list[str]) -> int:
    return int(data[1].split(" ")[2])


def get_password_length(data: list[str]) -> int:
    return int(data[2].split(" ")[2])


def reverse_string(input: str) -> str:
    return input[::-1]


seed = get_seed(data)
start = get_password_start(data)
l = get_password_length(data)

full_password = seed
for i in range(start + l):
    suffix_non_rev = full_password[i : i + i + 1]
    rev_suffix = reverse_string(suffix_non_rev)
    full_password += rev_suffix

password = full_password[start - 1 : start - 1 + l]
print("Password is: ")
print(password)
