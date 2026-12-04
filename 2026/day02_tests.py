from day02 import REPEATING_PATTERN_LENGTH, REPEATING_PATTERN, calculate, calculate2


def test_calculate_obbvb():
    program = "obbvb"
    assert calculate(program) == 16

def test_calculate_roygbv():
    program = "roygbv"
    assert calculate(program) == 11

def test_calculate_vbgyor():
    program = "vbgyor"
    assert calculate(program) == 30

def test_calculate_vvvvvv():
    program = "vvvvvv"
    assert calculate(program) == 35

def test_calculate2_rybryb():
    program = "rybryb"
    assert calculate2(program) == 32

def test_calculate2_rvvvbg():
    program = "rvvvbg"
    assert calculate2(program) == 33

def test_calculate2_groovyyoyo():
    program = "groovyyoyo"
    assert calculate2(program) == 55

def test_calculate2_roygbvroygbvroygbv():
    program = "roygbvroygbvroygbv"
    assert calculate2(program) == 103
