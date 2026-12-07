import os
from copy import deepcopy
import numpy as np

INPUTS_PATH = os.environ["INPUTS_PATH"]

with open(INPUTS_PATH + "/input_6.txt") as f:
    data = f.read().splitlines()

KNOWN_POINTS_COORDS = {1: [47, 30], 2: [29, 59], 3: [56, 35]}


def arange_data_to_dict(data: list[str]) -> dict[int, list[int]]:
    grid_dict = {}
    for grid_point in data:
        point, connected_to = grid_point.split("-")
        grid_dict[int(point)] = [int(conn) for conn in connected_to.split(",")]

    return grid_dict


def get_grid_points(grid: dict[int, list[int]]) -> set[int]:
    points = set(grid.keys())
    for conns in grid.values():
        points.update(conns)
    return points


def arange_outline(
    og_grid: dict[int, list[int]],
    grid: dict[int, list[int]],
    outmost_outline: list[int],
    starting_corner: int,
    square_grid: np.ndarray,
    grid_iteration: int,
):
    start_idx = square_grid.shape[0] - grid_iteration - 1
    num_stable_indices = grid_iteration - start_idx
    x_indices = (
        np.arange(grid_iteration, start_idx - 1, -1).tolist()
        + num_stable_indices * [start_idx]
        + np.arange(start_idx + 1, grid_iteration).tolist()
        + num_stable_indices * [grid_iteration]
    )
    y_indices = (
        num_stable_indices * [start_idx]
        + np.arange(start_idx, grid_iteration).tolist()
        + num_stable_indices * [grid_iteration]
        + np.arange(grid_iteration, start_idx, -1).tolist()
    )
    indices_cnt = 0
    x_idx, y_idx = x_indices[indices_cnt], y_indices[indices_cnt]
    square_grid[x_idx][y_idx] = starting_corner

    path = [starting_corner]
    corner_conns = grid[starting_corner]
    if start_idx == 0:
        next_point = corner_conns[0]
    else:
        for corn in corner_conns:
            aligned_to_next_point = square_grid[grid_iteration - 1, start_idx - 1]
            if aligned_to_next_point in og_grid[corn]:
                next_point = corn

    while True:
        path.append(next_point)
        indices_cnt += 1
        x_idx, y_idx = x_indices[indices_cnt], y_indices[indices_cnt]
        square_grid[x_idx][y_idx] = next_point

        next_point_candidates = grid[next_point]
        for point in next_point_candidates:
            if point not in path:
                if point in outmost_outline:
                    next_point = point

        if next_point in path:
            break

    return square_grid


def arange_grid(grid: dict[int, list[int]]) -> np.ndarray:
    grid_points = get_grid_points(grid)
    num_grid_points = len(grid_points)
    interconnected_grid = {}
    num_points_grid = {}
    for i in grid_points:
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

    square_size = int(np.sqrt(num_grid_points))
    square_grid = np.zeros((square_size, square_size))

    if len(candidates) == 1:
        return list(candidates.keys())[0]

    grid_iteration = square_size
    starting_corner = None
    for i in reversed(range(grid_iteration)):
        outmost_outline = []
        corners = []
        outer_shell_num_connections = 3

        for key in candidates:
            num_conns = len(candidates[key])
            if num_conns <= outer_shell_num_connections:
                outmost_outline.append(key)
                if num_conns == 2:
                    corners.append(key)

        if starting_corner == None:
            starting_corner = corners[0]
        else:
            for corn in corners:
                if set(previous_corner_conns).issubset(set(interconnected_grid[corn])):
                    starting_corner = corn

        outmost_outline.remove(starting_corner)

        square_grid = arange_outline(
            interconnected_grid,
            candidates,
            outmost_outline,
            starting_corner,
            square_grid,
            i,
        )

        # the corner's neighbours on its own ring, which the next ring's corner also touches
        previous_corner_conns = candidates[starting_corner]
        del candidates[starting_corner]
        for outline_key in outmost_outline:
            del candidates[outline_key]

        for cand in candidates:
            new_conns = []
            for conn in candidates[cand]:
                if conn not in outmost_outline:
                    new_conns.append(conn)

            candidates[cand] = new_conns

        if len(candidates) == 1:
            center_coord = square_grid.shape[0] // 2
            square_grid[center_coord][center_coord] = list(candidates.keys())[0]
            return square_grid

    return square_grid


grid = arange_data_to_dict(data)
square_grid = arange_grid(grid)

print("CENTER")
center_coord = square_grid.shape[0] // 2
print(square_grid[center_coord][center_coord])


def rotate_clockwise(matrix: np.ndarray) -> np.ndarray:
    size = matrix.shape[0]
    rotated = np.zeros_like(matrix)
    for row in range(size):
        for col in range(size):
            rotated[col][size - 1 - row] = matrix[row][col]
    return rotated


def mirror(matrix: np.ndarray) -> np.ndarray:
    size = matrix.shape[0]
    mirrored = np.zeros_like(matrix)
    for row in range(size):
        for col in range(size):
            mirrored[row][size - 1 - col] = matrix[row][col]
    return mirrored


def get_all_orientations(matrix: np.ndarray) -> list[np.ndarray]:
    orientations = []
    for start in [matrix, mirror(matrix)]:
        current = start
        for _ in range(4):
            orientations.append(current)
            current = rotate_clockwise(current)
    return orientations


def array_to_math_coords(row: int, col: int, size: int) -> tuple[int, int]:
    x = col
    y = size - 1 - row
    return x, y


def find_point(matrix: np.ndarray, point: int) -> tuple[int, int]:
    size = matrix.shape[0]
    for row in range(size):
        for col in range(size):
            if matrix[row][col] == point:
                return row, col
    raise ValueError(f"point {point} is not in the grid")


def get_shift(
    matrix: np.ndarray, known_points_coords: dict[int, list[int]]
) -> tuple[int, int] | None:
    # start of grid isnt 0,0
    size = matrix.shape[0]
    shift = None
    for point, (known_x, known_y) in known_points_coords.items():
        row, col = find_point(matrix, point)
        x, y = array_to_math_coords(row, col, size)
        point_shift = (known_x - x, known_y - y)
        if shift is None:
            shift = point_shift
        elif point_shift != shift:
            return None
    return shift


def orient_grid(
    square_grid: np.ndarray, known_points_coords: dict[int, list[int]]
) -> tuple[np.ndarray, tuple[int, int]]:
    for orientation in get_all_orientations(square_grid):
        shift = get_shift(orientation, known_points_coords)
        if shift is not None:
            return orientation, shift
    raise ValueError("no rotation or mirror of the grid matches the known points")


def get_math_coords(
    oriented_grid: np.ndarray, point: int, shift: tuple[int, int]
) -> tuple[int, int]:
    size = oriented_grid.shape[0]
    row, col = find_point(oriented_grid, point)
    x, y = array_to_math_coords(row, col, size)
    shift_x, shift_y = shift
    return x + shift_x, y + shift_y


oriented_grid, shift = orient_grid(square_grid, KNOWN_POINTS_COORDS)

print("ORIENTED")
print(get_math_coords(oriented_grid, 2026, shift))
