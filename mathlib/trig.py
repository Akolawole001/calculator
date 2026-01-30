"""
Trigonometric functions for the calculator.
All functions work with radians by default.
"""

import math


# Angle mode: 'radians' or 'degrees'
ANGLE_MODE = 'radians'


def set_angle_mode(mode: str) -> None:
    """
    Set the angle mode for trigonometric functions.
    
    Args:
        mode: Either 'radians' or 'degrees'
    
    Raises:
        ValueError: If mode is not valid
    """
    global ANGLE_MODE
    if mode not in ('radians', 'degrees'):
        raise ValueError(f"Invalid angle mode: {mode}. Use 'radians' or 'degrees'")
    ANGLE_MODE = mode


def get_angle_mode() -> str:
    """Return the current angle mode."""
    return ANGLE_MODE


def to_radians(angle: float) -> float:
    """Convert angle to radians based on current mode."""
    if ANGLE_MODE == 'degrees':
        return math.radians(angle)
    return angle


def from_radians(angle: float) -> float:
    """Convert angle from radians based on current mode."""
    if ANGLE_MODE == 'degrees':
        return math.degrees(angle)
    return angle


def sin(x: float) -> float:
    """Sine function."""
    return math.sin(to_radians(x))


def cos(x: float) -> float:
    """Cosine function."""
    return math.cos(to_radians(x))


def tan(x: float) -> float:
    """
    Tangent function.
    
    Note: May return very large values near asymptotes.
    """
    return math.tan(to_radians(x))


def asin(x: float) -> float:
    """
    Arcsine function.
    
    Raises:
        ValueError: If x is not in [-1, 1]
    """
    if not -1 <= x <= 1:
        raise ValueError(f"asin domain error: {x} not in [-1, 1]")
    return from_radians(math.asin(x))


def acos(x: float) -> float:
    """
    Arccosine function.
    
    Raises:
        ValueError: If x is not in [-1, 1]
    """
    if not -1 <= x <= 1:
        raise ValueError(f"acos domain error: {x} not in [-1, 1]")
    return from_radians(math.acos(x))


def atan(x: float) -> float:
    """Arctangent function."""
    return from_radians(math.atan(x))


def atan2(y: float, x: float) -> float:
    """Two-argument arctangent."""
    return from_radians(math.atan2(y, x))


def sinh(x: float) -> float:
    """Hyperbolic sine."""
    return math.sinh(x)


def cosh(x: float) -> float:
    """Hyperbolic cosine."""
    return math.cosh(x)


def tanh(x: float) -> float:
    """Hyperbolic tangent."""
    return math.tanh(x)


def asinh(x: float) -> float:
    """Inverse hyperbolic sine."""
    return math.asinh(x)


def acosh(x: float) -> float:
    """
    Inverse hyperbolic cosine.
    
    Raises:
        ValueError: If x < 1
    """
    if x < 1:
        raise ValueError(f"acosh domain error: {x} < 1")
    return math.acosh(x)


def atanh(x: float) -> float:
    """
    Inverse hyperbolic tangent.
    
    Raises:
        ValueError: If x is not in (-1, 1)
    """
    if not -1 < x < 1:
        raise ValueError(f"atanh domain error: {x} not in (-1, 1)")
    return math.atanh(x)
