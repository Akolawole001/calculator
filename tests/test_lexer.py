"""
Tests for the lexer module.
"""

import pytest
from calculator.core.lexer import Lexer, LexerError, Token, TokenType


class TestLexer:
    """Test the lexer functionality."""
    
    def test_single_number(self):
        """Test lexing a single number."""
        lexer = Lexer("42")
        tokens = lexer.tokenize()
        assert len(tokens) == 2  # NUMBER + EOF
        assert tokens[0].type == TokenType.NUMBER
        assert tokens[0].value == 42
    
    def test_float_number(self):
        """Test lexing a float."""
        lexer = Lexer("3.14")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.NUMBER
        assert abs(tokens[0].value - 3.14) < 1e-10
    
    def test_operators(self):
        """Test lexing operators."""
        lexer = Lexer("+ - * / ^")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.PLUS
        assert tokens[1].type == TokenType.MINUS
        assert tokens[2].type == TokenType.MULTIPLY
        assert tokens[3].type == TokenType.DIVIDE
        assert tokens[4].type == TokenType.POWER
    
    def test_parentheses(self):
        """Test lexing parentheses."""
        lexer = Lexer("()")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.LPAREN
        assert tokens[1].type == TokenType.RPAREN
    
    def test_identifier(self):
        """Test lexing identifier."""
        lexer = Lexer("sin")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == 'sin'
    
    def test_expression(self):
        """Test lexing a complete expression."""
        lexer = Lexer("2 + 3 * 4")
        tokens = lexer.tokenize()
        assert tokens[0].value == 2
        assert tokens[1].type == TokenType.PLUS
        assert tokens[2].value == 3
        assert tokens[3].type == TokenType.MULTIPLY
        assert tokens[4].value == 4
    
    def test_whitespace_ignored(self):
        """Test that whitespace is properly ignored."""
        lexer = Lexer("  2  +  3  ")
        tokens = lexer.tokenize()
        assert len(tokens) == 4  # 2, +, 3, EOF
    
    def test_function_call(self):
        """Test lexing a function call."""
        lexer = Lexer("sin(45)")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == 'sin'
        assert tokens[1].type == TokenType.LPAREN
        assert tokens[2].type == TokenType.NUMBER
        assert tokens[3].type == TokenType.RPAREN
    
    def test_invalid_character(self):
        """Test that invalid character raises error."""
        lexer = Lexer("2 @ 3")
        with pytest.raises(LexerError):
            lexer.tokenize()
    
    def test_invalid_number_format(self):
        """Test that invalid number format raises error."""
        lexer = Lexer("3.14.15")
        with pytest.raises(LexerError):
            lexer.tokenize()
