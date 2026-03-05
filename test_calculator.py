import pytest
from calculator import QuickCalc, CalculatorApp

def test_add():
    calc = QuickCalc()
    assert calc.add(5, 3) == 8

def test_subtract():
    calc = QuickCalc()
    assert calc.subtract(10, 4) == 6

def test_multiply():
    calc = QuickCalc()
    assert calc.multiply(6, 7) == 42

def test_divide():
    calc = QuickCalc()
    assert calc.divide(10, 2) == 5

def test_divide_by_zero():
    calc = QuickCalc()
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calc.divide(5, 0)

def test_add_negative_numbers():
    calc = QuickCalc()
    assert calc.add(-5, -3) == -8

def test_decimal_numbers():
    calc = QuickCalc()
    assert calc.add(2.5, 3.1) == 5.6

def test_large_numbers():
    calc = QuickCalc()
    assert calc.multiply(1000000, 1000000) == 1000000000000


def test_integration_full_interaction():
    app = CalculatorApp()
    app.input("5")
    app.input("+")
    app.input("3")
    app.input("=")
    assert float(app.display) == 8.0

def test_integration_clear_resets_display():
    app = CalculatorApp()
    app.input("5")
    app.input("+")
    app.input("C")
    assert app.display == "0"