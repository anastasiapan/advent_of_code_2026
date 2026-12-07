import os
from copy import deepcopy

INPUTS_PATH = os.environ["INPUTS_PATH"]

with open(INPUTS_PATH + "/input_6.txt") as f:
    data = f.read().splitlines()


def arange_data_to_dict(data: list[str]) -> dict[int, list[int]]:
    grid_dict = {}
    for grid_point in data:
        point, connected_to = grid_point.split("-")
        grid_dict[int(point)] = [int(conn) for conn in connected_to.split(",")]

    return grid_dict


def get_num_grid_points(grid: dict[int, list[int]]) -> int:
    max_items = max(grid.items())
    return max(max(max_items[1]), max_items[0])


def get_center(grid: dict[int, list[int]]) -> int:
    # center needs to have the most interconnected points
    num_grid_points = get_num_grid_points(grid)
    interconnected_grid = {}
    num_points_grid = {}
    for i in range(1, num_grid_points + 1):
        interconnected_grid[i] = []
        num_points_grid[i] = 0
        for point, conns in grid.items():
            if point == i:
                interconnected_grid[i] += conns
            else:
                if i in conns:
                    interconnected_grid[i].append(point)
        interconnected_grid[i] = list(set(interconnected_grid[i]))
        num_points_grid[i] = len(interconnected_grid[i])

    candidates = deepcopy(interconnected_grid)
    if len(candidates) == 1:
        return list(candidates.keys())[0]

    while True:
        rejected_keys = []
        outer_shell_num_connections = 3

        for key in candidates:
            num_conns = len(candidates[key])
            if num_conns <= outer_shell_num_connections:
                rejected_keys.append(key)

        for rej_key in rejected_keys:
            del candidates[rej_key]

        for cand in candidates:
            new_conns = []
            for conn in candidates[cand]:
                if conn not in rejected_keys:
                    new_conns.append(conn)

            candidates[cand] = new_conns

        if len(candidates) == 1:
            break

    return list(candidates.keys())[0]


grid = arange_data_to_dict(data)
center = get_center(grid)
print(center)
