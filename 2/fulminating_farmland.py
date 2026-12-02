import os
import math
import numpy as np

INPUTS_PATH = os.environ["INPUTS_PATH"]

input = []

with open(INPUTS_PATH + "/input_2.txt") as f:
    data = f.read()

# indexing of waypoints roygbv -> 012345
distances_arr = np.array(
    [
        [6.0, 1.0, 2.0, 3.0, 4.0, 5.0],
        [5.0, 6.0, 1.0, 2.0, 3.0, 4.0],
        [4.0, 5.0, 6.0, 1.0, 2.0, 3.0],
        [3.0, 4.0, 5.0, 6.0, 1.0, 2.0],
        [2.0, 3.0, 4.0, 5.0, 6.0, 1.0],
        [1.0, 2.0, 3.0, 4.0, 5.0, 6.0],
    ]
)
idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

prev = "r"
total_distance = 0
for i in data:
    total_distance += distances_arr[idx[prev], idx[i]]
    prev = i

print(total_distance)
