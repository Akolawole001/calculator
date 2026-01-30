"""
Logarithmic and exponential functions for the calculator.
"""

import math


def log(x: float, base: float = math.e) -> float:
    """
    Logarithm with specified base (natural log by default).
    
    Args:
        x: The value
        base: The logarithm base (default: e for natural log)
    
    Raises:
        ValueError: If x <= 0 or base <= 0 or base == 1
    """
    if x <= 0:
        raise ValueError(f"log domain error: {x} <= 0")
    if base <= 0:
        raise ValueError(f"log base error: {base} <= 0")
    if base == 1:
        raise ValueError("log base cannot be 1")
    
    return math.log(x, base)


def ln(x: float) -> float:
    """
    Natural logarithm (base e).
    
    Raises:
        ValueError: If x <= 0
    """
    if x <= 0:
        raise ValueError(f"ln domain error: {x} <= 0")
    return math.log(x)


def log10(x: float) -> float:
    """
    Common logarithm (base 10).
    
    Raises:
        ValueError: If x <= 0
    """
    if x <= 0:
        raise ValueError(f"log10 domain error: {x} <= 0")
    return math.log10(x)


def log2(x: float) -> float:
    """
    Binary logarithm (base 2).
    
    Raises:
        ValueError: If x <= 0
    """
    if x <= 0:
        raise ValueError(f"log2 domain error: {x} <= 0")
    return math.log2(x)


def exp(x: float) -> float:
    """
    Exponential function (e^x).
    
    Raises:
        OverflowError: If result is too large
    """
    try:
        result = math.exp(x)
        if math.isinf(result):
            raise OverflowError(f"exp({x}) overflow")
        return result
    except OverflowError:
        raise OverflowError(f"exp({x}) overflow")
