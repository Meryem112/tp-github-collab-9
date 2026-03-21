# tests/test_calculator.py
from src.calculator import add, subtract

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 2) == 3

import pytest
from src.calculator import add, subtract, divide  # Ajoutez "divide" à l'import

# ... les tests existants pour add et subtract ...

# Ajoutez ces nouveaux tests à la fin du fichier
def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division par zero est impossible"):
        divide(5, 0)
        