#!/usr/bin/env python3
from collections import Counter
from itertools import cycle, product

from tools.input import read_input


FILENAME_INPUT = "day02.input.txt"
REPEATING_PATTERN = "roygbv"
REPEATING_PATTERN_LENGTH = len(REPEATING_PATTERN)


def prepare(data_string: str) -> iter:
    return data_string.strip()


def calculate(program_str):
    pattern_index = 0
    program = iter(f"r{program_str}")  # program start from red
    color: str = next(program)
    steps_count = 0
    cycle_repeating_pattern = cycle(REPEATING_PATTERN)
    for element in cycle_repeating_pattern:
        pattern_index += 1
        if element == color:
            try:
                color = next(program)
                pattern_index = 0
            except StopIteration:
                return steps_count
        if REPEATING_PATTERN_LENGTH < pattern_index:
            raise ValueError("Your pattern has color that not exists in the REPEATING_PATTERN")
        steps_count += 1

    return steps_count


def calculate2(program_str):
    colors_counter = Counter(program_str)
    p = product(colors_counter.keys(), colors_counter.keys())
    positions = {}
    for el in p:
        pos1 = REPEATING_PATTERN.index(el[0])
        pos2 = REPEATING_PATTERN.index(el[1])
        if pos1 < pos2:
            el_length = pos2 - pos1
        elif pos1 > pos2:
            el_length = REPEATING_PATTERN_LENGTH - pos1 + pos2
        else:
            continue
        positions[el] = el_length
        # print(el, el_length)

    colors_from_r = list(colors_counter)
    colors_from_r.remove('r')
    # print(colors_from_r)
    point0 = 'r'
    total_steps = colors_counter['r'] * REPEATING_PATTERN_LENGTH
    while colors_from_r:
        max_length = 0
        point1 = None
        for position, length in positions.items():
            if position[0] == point0 and position[1] in colors_from_r and max_length < length:
                max_length = length
                point1 = position[1]
        # print(point0, point1, max_length)
        point0 = point1
        colors_from_r.remove(point1)
        total_steps += max_length + REPEATING_PATTERN_LENGTH * (colors_counter[point1] - 1)
    return total_steps


if __name__ == "__main__":
    data = read_input(FILENAME_INPUT)
    program_data = prepare(data)

    res1 = calculate(program_data)
    print(f"Starting at a red waypoint, the program cause the robot travels: {res1}")

    res2 = calculate2(program_data)
    print(f"Rearranged program cause the rebot to travel: {res2}")
