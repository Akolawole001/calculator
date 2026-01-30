"""
Security limits and guardrails for the calculator.
Prevents resource exhaustion and abuse.
"""

import signal
from contextlib import contextmanager
from typing import Callable, Any


class SecurityError(Exception):
    """Raised when security limits are exceeded."""
    pass


class TimeoutError(SecurityError):
    """Raised when execution timeout is exceeded."""
    pass


# Configuration
MAX_EXPRESSION_LENGTH = 1000  # Maximum characters in input
MAX_AST_DEPTH = 100  # Maximum nesting depth
MAX_EXECUTION_TIME = 5.0  # Maximum seconds for evaluation


def validate_expression_length(expression: str) -> None:
    """
    Validate that expression length is within limits.
    
    Args:
        expression: The input expression
    
    Raises:
        SecurityError: If expression is too long
    """
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise SecurityError(
            f"Expression too long: {len(expression)} chars "
            f"(max: {MAX_EXPRESSION_LENGTH})"
        )


def validate_ast_depth(depth: int) -> None:
    """
    Validate that AST depth is within limits.
    
    Args:
        depth: Current depth
    
    Raises:
        SecurityError: If depth exceeds limit
    """
    if depth > MAX_AST_DEPTH:
        raise SecurityError(
            f"Expression too deeply nested: {depth} levels "
            f"(max: {MAX_AST_DEPTH})"
        )


@contextmanager
def timeout(seconds: float):
    """
    Context manager to enforce timeout on operations.
    
    Args:
        seconds: Maximum execution time
    
    Raises:
        TimeoutError: If operation exceeds timeout
    
    Note: Only works on Unix-like systems (not Windows)
    """
    def timeout_handler(signum, frame):
        raise TimeoutError(f"Operation exceeded {seconds} second timeout")
    
    # Set up signal handler
    try:
        old_handler = signal.signal(signal.SIGALRM, timeout_handler)
        signal.setitimer(signal.ITIMER_REAL, seconds)
        try:
            yield
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old_handler)
    except AttributeError:
        # signal.SIGALRM not available (Windows)
        # Just run without timeout
        yield


def safe_execute(func: Callable, *args, timeout_seconds: float = MAX_EXECUTION_TIME, **kwargs) -> Any:
    """
    Execute a function with timeout protection.
    
    Args:
        func: Function to execute
        *args: Positional arguments for func
        timeout_seconds: Maximum execution time
        **kwargs: Keyword arguments for func
    
    Returns:
        Result of func
    
    Raises:
        TimeoutError: If execution exceeds timeout
    """
    with timeout(timeout_seconds):
        return func(*args, **kwargs)


def sanitize_input(expression: str) -> str:
    """
    Sanitize user input.
    
    Args:
        expression: Raw input string
    
    Returns:
        Sanitized expression
    """
    # Strip leading/trailing whitespace
    expression = expression.strip()
    
    # Validate length
    validate_expression_length(expression)
    
    return expression
