import pytest
from calculator import *

def test_simple_interest_correct():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(2000, 3.5, 1) == 70.0

def test_simple_interest_zero():
    assert calculate_simple_interest(0, 5, 2) == 0.0
    assert calculate_simple_interest(1000, 0, 2) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0

def test_simple_interest_negative_raises():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, 5, -2)

def test_compound_interest_correct():
    assert calculate_compound_interest(1000, 5, 2, 1) == pytest.approx(1102.5)
    assert calculate_compound_interest(1000, 5, 2, 4) == pytest.approx(1104.49, rel=1e-2)

def test_compound_interest_zero():
    assert calculate_compound_interest(0, 5, 2, 1) == 0.0
    assert calculate_compound_interest(1000, 0, 2, 1) == pytest.approx(1000.0)
    assert calculate_compound_interest(1000, 5, 0, 1) == pytest.approx(1000.0)

def test_compound_interest_negative_raises():
    with pytest.raises(ValueError):
        calculate_compound_interest(-100, 5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, -5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 5, -2)

def test_compound_interest_invalid_n():
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=-1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=1.5)

def test_tax_correct():
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(500, 0) == 0.0
    assert calculate_tax(200, 100) == 200.0

def test_tax_zero():
    assert calculate_tax(0, 13) == 0.0

def test_tax_invalid_rate():
    with pytest.raises(ValueError):
        calculate_tax(1000, -1)
    with pytest.raises(ValueError):
        calculate_tax(1000, 101)