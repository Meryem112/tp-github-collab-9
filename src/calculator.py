#src/calculator.py
#module de calcule - opération de base

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    """Retourne la division de a par b. Lance une exception si b = 0."""
    if b == 0:
        raise ValueError("Division par zero est impossible")  # ← 4 espaces avant raise
    return a / b
    