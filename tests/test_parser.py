"""
Tests for the parser module.
"""

import pytest
from calculator.core.lexer import Lexer
from calculator.core.parser import Parser, ParserError, parse_expression
from calculator.core.ast import NumberNode, BinaryOpNode, UnaryOpNode, FunctionCallNode, ConstantNode


class TestParser:
    """Test the parser functionality."""
    
    def test_simple_number(self):
        """Test parsing a simple number."""
        ast = parse_expression("42")
        assert isinstance(ast, NumberNode)
        assert ast.value == 42
    
    def test_addition(self):
        """Test parsing addition."""
        ast = parse_expression("2 + 3")
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.left, NumberNode)
        assert isinstance(ast.right, NumberNode)
        assert ast.left.value == 2
        assert ast.right.value == 3
    
    def test_multiplication_precedence(self):
        """Test that multiplication has higher precedence than addition."""
        ast = parse_expression("2 + 3 * 4")
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.left, NumberNode)
        assert ast.left.value == 2
        assert isinstance(ast.right, BinaryOpNode)
        assert ast.right.operator == '*'
    
    def test_parentheses(self):
        """Test that parentheses override precedence."""
        ast = parse_expression("(2 + 3) * 4")
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '*'
        assert isinstance(ast.left, BinaryOpNode)
        assert ast.left.operator == '+'
        assert isinstance(ast.right, NumberNode)
        assert ast.right.value == 4
    
    def test_power_right_associative(self):
        """Test that power operator is right associative."""
        ast = parse_expression("2 ^ 3 ^ 2")
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '^'
        assert isinstance(ast.left, NumberNode)
        assert ast.left.value == 2
        assert isinstance(ast.right, BinaryOpNode)
        assert ast.right.operator == '^'
        assert ast.right.left.value == 3
        assert ast.right.right.value == 2
    
    def test_unary_minus(self):
        """Test parsing unary minus."""
        ast = parse_expression("-5")
        assert isinstance(ast, UnaryOpNode)
        assert ast.operator == '-'
        assert isinstance(ast.operand, NumberNode)
        assert ast.operand.value == 5
    
    def test_unary_plus(self):
        """Test parsing unary plus."""
        ast = parse_expression("+5")
        assert isinstance(ast, UnaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.operand, NumberNode)
        assert ast.operand.value == 5
    
    def test_function_call_one_arg(self):
        """Test parsing function call with one argument."""
        ast = parse_expression("sin(45)")
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'sin'
        assert len(ast.args) == 1
        assert isinstance(ast.args[0], NumberNode)
        assert ast.args[0].value == 45
    
    def test_function_call_two_args(self):
        """Test parsing function call with two arguments."""
        ast = parse_expression("log(100, 10)")
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'log'
        assert len(ast.args) == 2
        assert ast.args[0].value == 100
        assert ast.args[1].value == 10
    
    def test_constant(self):
        """Test parsing constant."""
        ast = parse_expression("pi")
        assert isinstance(ast, ConstantNode)
        assert ast.name == 'pi'
    
    def test_complex_expression(self):
        """Test parsing complex expression."""
        ast = parse_expression("sin(pi/2) + log10(100)")
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.left, FunctionCallNode)
        assert isinstance(ast.right, FunctionCallNode)
    
    def test_nested_functions(self):
        """Test parsing nested function calls."""
        ast = parse_expression("sin(cos(0))")
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'sin'
        assert isinstance(ast.args[0], FunctionCallNode)
        assert ast.args[0].name == 'cos'
    
    def test_empty_expression_error(self):
        """Test that empty expression raises error."""
        with pytest.raises(ParserError):
            parse_expression("")
    
    def test_unmatched_parenthesis_error(self):
        """Test that unmatched parenthesis raises error."""
        with pytest.raises(ParserError):
            parse_expression("(2 + 3")
    
    def test_invalid_syntax_error(self):
        """Test that invalid syntax raises error."""
        with pytest.raises(ParserError):
            parse_expression("2 + + 3")
    
    def test_missing_operand_error(self):
        """Test that missing operand raises error."""
        with pytest.raises(ParserError):
            parse_expression("2 +")
