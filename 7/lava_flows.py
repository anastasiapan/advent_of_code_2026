import os
import enum

INPUTS_PATH = os.environ["INPUTS_PATH"]

with open(INPUTS_PATH + "/input_7.txt") as f:
    data = f.read().splitlines()

SHOVEL = "SHOVEL"
QUANTUM_BARREL = "X"


class LOCATION_TYPE(enum.Enum):
    AT = 0
    BETWEEN = 1
    FROM = 2


def get_location_option(data: str) -> LOCATION_TYPE:
    if "between" in data:
        return LOCATION_TYPE.BETWEEN
    if "from" in data:
        return LOCATION_TYPE.FROM
    return LOCATION_TYPE.AT


def get_between_parents(data: str) -> list[str]:
    data_list = data.split()
    return [data_list[-3], data_list[-1]]


def get_from_parents_and_offset(data: str) -> tuple[str, list[int]]:
    data_list = data.split()
    offset = data_list[-3].split(",")
    return (data_list[-1], [int(offset[0]), int(offset[1])])


def get_location(data: str) -> list[int]:
    data_list = data.split()
    coordinates = data_list[-1].split(",")
    return [int(coordinates[0]), int(coordinates[1])]


def get_location_parents_and_type(data: str) -> tuple[LOCATION_TYPE, tuple[str], any]:
    location_type = get_location_option(data)
    if location_type == LOCATION_TYPE.BETWEEN:
        return (location_type, get_between_parents(data), None)
    elif location_type == LOCATION_TYPE.FROM:
        from_result = get_from_parents_and_offset(data)
        return (location_type, [from_result[0]], from_result[1])
    else:
        return (location_type, None, get_location(data))


def add_coefficient(coefficients: dict, point: str, value) -> None:
    coefficients[point] = coefficients.get(point, 0) + value
    if abs(coefficients[point]) < 0.000001:
        del coefficients[point]


def build_equation(location_info: str) -> tuple[dict, list[float]]:
    point = location_info.split()[0]
    location_type, location_parents, metadata = get_location_parents_and_type(
        location_info
    )
    coefficients = {}
    if location_type == LOCATION_TYPE.AT:
        add_coefficient(coefficients, point, 1)
        total = metadata
    elif location_type == LOCATION_TYPE.FROM:
        add_coefficient(coefficients, point, 1)
        add_coefficient(coefficients, location_parents[0], -1)
        total = metadata
    else:
        add_coefficient(coefficients, point, 2)
        add_coefficient(coefficients, location_parents[0], -1)
        add_coefficient(coefficients, location_parents[1], -1)
        total = [0, 0]

    return coefficients, [total[0], total[1]]


def subtract_equation(
    coefficients: dict, total: list, other_coefficients: dict, other_total: list, factor
) -> None:
    for point, coefficient in other_coefficients.items():
        add_coefficient(coefficients, point, -factor * coefficient)
    total[0] -= factor * other_total[0]
    total[1] -= factor * other_total[1]


def find_item_location(item_name):
    equation_for_point = {}
    for location_info in data:
        coefficients, total = build_equation(location_info)

        already_solved_points = [
            point for point in coefficients if point in equation_for_point
        ]
        for point in already_solved_points:
            point_coefficients, point_total = equation_for_point[point]
            subtract_equation(
                coefficients,
                total,
                point_coefficients,
                point_total,
                coefficients[point],
            )

        if len(coefficients) == 0:
            continue

        solved_point = next(iter(coefficients))
        solved_point_coefficient = coefficients[solved_point]
        coefficients = {
            point: coefficient / solved_point_coefficient
            for point, coefficient in coefficients.items()
        }
        total = [
            total[0] / solved_point_coefficient,
            total[1] / solved_point_coefficient,
        ]

        for other_coefficients, other_total in equation_for_point.values():
            if solved_point in other_coefficients:
                subtract_equation(
                    other_coefficients,
                    other_total,
                    coefficients,
                    total,
                    other_coefficients[solved_point],
                )

        equation_for_point[solved_point] = (coefficients, total)

    if item_name not in equation_for_point:
        return None

    coefficients, total = equation_for_point[item_name]
    if len(coefficients) != 1:
        return None

    return [round(total[0], 6), round(total[1], 6)]


barrel_position = find_item_location(SHOVEL)
print("Shovel is at: ")
print(barrel_position)

barrel_position = find_item_location(QUANTUM_BARREL)
print("Barrel of quantum uncertainty is at: ")
print(barrel_position)
