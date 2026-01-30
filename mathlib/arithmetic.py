"""
Basic arithmetic operations for the calculator.
"""

import math


def add(a: float, b: float) -> float:
    """Addition."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtraction."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiplication."""
    return a * b


def divide(a: float, b: float) -> float:
    """
    Division with zero check.
    
    Raises:
        ZeroDivisionError: If b is zero
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero")
    return a / b


def power(a: float, b: float) -> float:
    """
    Exponentiation.
    
    Raises:
        ValueError: If operation would result in complex number
        OverflowError: If result is too large
    """
    try:
        result = a ** b
        if math.isnan(result):
            raise ValueError(f"Invalid operation: {a}^{b}")
        if math.isinf(result):
            raise OverflowError(f"Result too large: {a}^{b}")
        return result
    except ValueError as e:
        raise ValueError(f"Invalid operation: {a}^{b}") from e


def sqrt(x: float) -> float:
    """
    Square root.
    
    Raises:
        ValueError: If x is negative
    """
    if x < 0:
        raise ValueError(f"Square root of negative number: {x}")
    return math.sqrt(x)


def abs_value(x: float) -> float:
    """Absolute value."""
    return abs(x)


def floor(x: float) -> float:
    """Floor function."""
    return math.floor(x)


def ceil(x: float) -> float:
    """Ceiling function."""
    return math.ceil(x)


def round_value(x: float, decimals: int = 0) -> float:
    """Round to specified decimal places."""
    return round(x, decimals)
