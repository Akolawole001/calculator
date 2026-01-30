"""
Tests for the evaluator module.
"""

import pytest
import math
from calculator.core.parser import parse_expression
from calculator.core.evaluator import Evaluator, EvaluationError


class TestEvaluator:
    """Test the evaluator functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.evaluator = Evaluator()
    
    def eval(self, expression: str) -> float:
        """Helper to parse and evaluate expression."""
        ast = parse_expression(expression)
        return self.evaluator.evaluate(ast)
    
    def test_simple_number(self):
        """Test evaluating a simple number."""
        result = self.eval("42")
        assert result == 42
    
    def test_addition(self):
        """Test addition."""
        result = self.eval("2 + 3")
        assert result == 5
    
    def test_subtraction(self):
        """Test subtraction."""
        result = self.eval("10 - 3")
        assert result == 7
    
    def test_multiplication(self):
        """Test multiplication."""
        result = self.eval("4 * 5")
        assert result == 20
    
    def test_division(self):
        """Test division."""
        result = self.eval("20 / 4")
        assert result == 5
    
    def test_power(self):
        """Test exponentiation."""
        result = self.eval("2 ^ 3")
        assert result == 8
    
    def test_precedence(self):
        """Test operator precedence."""
        result = self.eval("2 + 3 * 4")
        assert result == 14
    
    def test_parentheses(self):
        """Test parentheses override precedence."""
        result = self.eval("(2 + 3) * 4")
        assert result == 20
    
    def test_unary_minus(self):
        """Test unary minus."""
        result = self.eval("-5")
        assert result == -5
    
    def test_unary_plus(self):
        """Test unary plus."""
        result = self.eval("+5")
        assert result == 5
    
    def test_division_by_zero(self):
        """Test that division by zero raises error."""
        with pytest.raises(EvaluationError):
            self.eval("1 / 0")
    
    def test_sqrt(self):
        """Test square root function."""
        result = self.eval("sqrt(16)")
        assert result == 4
    
    def test_sqrt_negative(self):
        """Test that sqrt of negative raises error."""
        with pytest.raises(EvaluationError):
            self.eval("sqrt(-1)")
    
    def test_sin(self):
        """Test sine function."""
        result = self.eval("sin(0)")
        assert abs(result) < 1e-10  # Should be very close to 0
    
    def test_cos(self):
        """Test cosine function."""
        result = self.eval("cos(0)")
        assert abs(result - 1) < 1e-10  # Should be very close to 1
    
    def test_log10(self):
        """Test log10 function."""
        result = self.eval("log10(100)")
        assert result == 2
    
    def test_log10_negative(self):
        """Test that log of negative raises error."""
        with pytest.raises(EvaluationError):
            self.eval("log10(-1)")
    
    def test_ln(self):
        """Test natural logarithm."""
        result = self.eval("ln(e)")
        assert abs(result - 1) < 1e-10
    
    def test_exp(self):
        """Test exponential function."""
        result = self.eval("exp(0)")
        assert result == 1
    
    def test_constant_pi(self):
        """Test pi constant."""
        result = self.eval("pi")
        assert abs(result - math.pi) < 1e-10
    
    def test_constant_e(self):
        """Test e constant."""
        result = self.eval("e")
        assert abs(result - math.e) < 1e-10
    
    def test_complex_expression(self):
        """Test complex expression."""
        result = self.eval("2 * (3 + 4) - 5")
        assert result == 9
    
    def test_nested_functions(self):
        """Test nested function calls."""
        result = self.eval("sqrt(sqrt(16))")
        assert result == 2
    
    def test_function_with_expression_arg(self):
        """Test function with expression as argument."""
        result = self.eval("sqrt(4 + 5)")
        assert result == 3
    
    def test_unknown_function(self):
        """Test that unknown function raises error."""
        with pytest.raises(EvaluationError):
            self.eval("unknown_func(5)")
    
    def test_unknown_constant(self):
        """Test that unknown constant raises error."""
        with pytest.raises(EvaluationError):
            self.eval("unknown_const")
    
    def test_abs(self):
        """Test absolute value."""
        result = self.eval("abs(-5)")
        assert result == 5
    
    def test_floor(self):
        """Test floor function."""
        result = self.eval("floor(3.7)")
        assert result == 3
    
    def test_ceil(self):
        """Test ceiling function."""
        result = self.eval("ceil(3.2)")
        assert result == 4
    
    def test_two_arg_function(self):
        """Test function with two arguments."""
        result = self.eval("log(100, 10)")
        assert abs(result - 2) < 1e-10
