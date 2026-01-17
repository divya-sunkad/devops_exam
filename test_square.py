# test_square.py
from square import num

def test_square_positive():
    assert num(2) == 4

def test_square_negative():
    assert num(-2) == 4

def test_square_zero():
    assert num(0) == 0