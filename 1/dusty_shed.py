import os
import math

INPUTS_PATH = os.environ["INPUTS_PATH"]

input = []

with open(INPUTS_PATH + "/input_1.txt") as f:
    data_str = f.read().splitlines()
    data = [float(d) for d in data_str]

unique_data = list(set(data))
counters = [0.0 for _ in range(len(unique_data))]
counters_dict = dict(zip(unique_data, [0.0 for _ in range(len(unique_data))]))

for input in data:
    counters_dict[input] += 1

sorted_dict = dict(
    sorted(counters_dict.items(), reverse=True, key=lambda item: item[1])
)
most_common_nums = list(sorted_dict.keys())[0:3]
print("Most common numbers")
print(most_common_nums)
result = math.prod(most_common_nums)
print(result)

print("Least common numbers")
least_common_nums = list(sorted_dict.keys())[-3:]
print(least_common_nums)
result = math.prod(least_common_nums)
print(result)
