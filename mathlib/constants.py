"""
Mathematical constants for the calculator.
"""

import math
from decimal import Decimal


# Standard mathematical constants
CONSTANTS = {
    'pi': math.pi,
    'e': math.e,
    'tau': math.tau,  # 2 * pi
    'phi': (1 + math.sqrt(5)) / 2,  # Golden ratio
    'inf': math.inf,
    'nan': math.nan,
}


def get_constant(name: str) -> float:
    """
    Get a mathematical constant by name.
    
    Args:
        name: Name of the constant (case-insensitive)
    
    Returns:
        The constant value
    
    Raises:
        ValueError: If constant name is not recognized
    """
    name_lower = name.lower()
    if name_lower in CONSTANTS:
        return CONSTANTS[name_lower]
    raise ValueError(f"Unknown constant: {name}")


def list_constants() -> list[str]:
    """Return a list of all available constant names."""
    return sorted(CONSTANTS.keys())
