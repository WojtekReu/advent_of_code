#!/usr/bin/env python3
from collections import Counter

from tools.input import read_input


FILENAME_TEST = "day01.test.txt"
FILENAME_INPUT = "day01.input.txt"
MOST_OFTEN_NUMBER = 3
LEAST_COMMON_NUMBER = 3


def prepare(data: str):
    return Counter(int(s) for s in data.splitlines())


def calculate(containers_count):
    most_common = containers_count.most_common(MOST_OFTEN_NUMBER)
    result = 1
    for container, _ in most_common:
        result *= container
    return most_common, result


def calculate2(containers_count):
    least_common = containers_count.most_common()[-LEAST_COMMON_NUMBER:]
    result = 1
    for container, _ in least_common:
        result *= container
    return least_common, result


if __name__ == "__main__":
    data = read_input(FILENAME_INPUT)
    containers_count = prepare(data)

    most_common, res1 = calculate(containers_count)
    print("3 most: ", most_common)
    print(f"Result: {res1}")

    least_common, res2 = calculate2(containers_count)
    print("3 least: ", least_common)
    print(f"Result: {res2}")

