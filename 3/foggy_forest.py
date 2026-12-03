import os
import numpy as np

INPUTS_PATH = os.environ["INPUTS_PATH"]

input = []

with open(INPUTS_PATH + "/input_3.txt") as f:
    data = f.read().splitlines()

forest_size = len(data)
forest_arr = None
for row in data:
    bin_row = [1 if x == "#" else 0 for x in row]
    bin_row = np.array(bin_row).reshape(1, forest_size)
    if forest_arr is None:
        forest_arr = bin_row
    else:
        forest_arr = np.vstack([forest_arr, bin_row])

num_squares = 0
should_count_rotated = True
for x, row in enumerate(forest_arr):
    for y, num in enumerate(row):
        is_tree = num == 1
        if is_tree:
            for square_size in range(1, forest_size):
                within_range = (y + square_size < forest_size) and (
                    x + square_size < forest_size
                )
                if within_range:
                    top_left = x, y
                    top_right = x, y + square_size
                    bottom_left = x + square_size, y
                    bottom_right = x + square_size, y + square_size

                    are_trees_in_corners = (
                        (forest_arr[top_right] == 1)
                        and (forest_arr[bottom_right] == 1)
                        and (forest_arr[bottom_left] == 1)
                    )

                    if are_trees_in_corners:
                        num_squares += 1

                if should_count_rotated:
                    rotated_square_size = square_size + 1
                    for size in range(1, rotated_square_size):
                        top_right = x + size, y + rotated_square_size - size
                        bottom_right = (
                            top_right[0] + rotated_square_size - size,
                            top_right[1] - size,
                        )
                        bottom_left = (
                            bottom_right[0] - size,
                            bottom_right[1] - rotated_square_size + size,
                        )

                        out_of_range = False
                        for coord in top_right:
                            if coord >= forest_size or coord < 0:
                                out_of_range = True
                        for coord in bottom_right:
                            if coord >= forest_size or coord < 0:
                                out_of_range = True
                        for coord in bottom_left:
                            if coord >= forest_size or coord < 0:
                                out_of_range = True

                        if out_of_range:
                            continue

                        are_trees_in_corners = (
                            (forest_arr[top_right] == 1)
                            and (forest_arr[bottom_right] == 1)
                            and (forest_arr[bottom_left] == 1)
                        )

                        if are_trees_in_corners:
                            num_squares += 1


print(num_squares)
