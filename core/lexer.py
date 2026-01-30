"""
Lexer for tokenizing calculator expressions.
Converts raw input strings into a sequence of tokens.
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import Optional


class TokenType(Enum):
    """Token types for the calculator."""
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    POWER = auto()
    LPAREN = auto()
    RPAREN = auto()
    COMMA = auto()
    IDENTIFIER = auto()  # For functions and constants
    EOF = auto()


@dataclass
class Token:
    """Represents a single token."""
    type: TokenType
    value: Optional[any] = None
    position: int = 0
    
    def __repr__(self) -> str:
        if self.value is not None:
            return f"Token({self.type.name}, {self.value})"
        return f"Token({self.type.name})"


class LexerError(Exception):
    """Raised when lexer encounters invalid input."""
    pass


class Lexer:
    """
    Tokenizes input expressions.
    Rejects invalid characters for security.
    """
    
    def __init__(self, text: str):
        self.text = text
        self.position = 0
        self.current_char = self.text[0] if text else None
    
    def advance(self) -> None:
        """Move to the next character."""
        self.position += 1
        if self.position >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.position]
    
    def skip_whitespace(self) -> None:
        """Skip whitespace characters."""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()
    
    def read_number(self) -> Token:
        """Read a number (integer or float)."""
        start_pos = self.position
        num_str = ''
        
        while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
            num_str += self.current_char
            self.advance()
        
        # Validate the number format
        if num_str.count('.') > 1:
            raise LexerError(f"Invalid number format at position {start_pos}: {num_str}")
        
        try:
            value = float(num_str)
        except ValueError:
            raise LexerError(f"Invalid number at position {start_pos}: {num_str}")
        
        return Token(TokenType.NUMBER, value, start_pos)
    
    def read_identifier(self) -> Token:
        """Read an identifier (function name or constant)."""
        start_pos = self.position
        identifier = ''
        
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            identifier += self.current_char
            self.advance()
        
        return Token(TokenType.IDENTIFIER, identifier, start_pos)
    
    def tokenize(self) -> list[Token]:
        """Convert input text into a list of tokens."""
        tokens = []
        
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            
            if self.current_char.isdigit() or self.current_char == '.':
                tokens.append(self.read_number())
                continue
            
            if self.current_char.isalpha() or self.current_char == '_':
                tokens.append(self.read_identifier())
                continue
            
            # Single character tokens
            pos = self.position
            if self.current_char == '+':
                tokens.append(Token(TokenType.PLUS, '+', pos))
                self.advance()
            elif self.current_char == '-':
                tokens.append(Token(TokenType.MINUS, '-', pos))
                self.advance()
            elif self.current_char == '*':
                tokens.append(Token(TokenType.MULTIPLY, '*', pos))
                self.advance()
            elif self.current_char == '/':
                tokens.append(Token(TokenType.DIVIDE, '/', pos))
                self.advance()
            elif self.current_char == '^':
                tokens.append(Token(TokenType.POWER, '^', pos))
                self.advance()
            elif self.current_char == '(':
                tokens.append(Token(TokenType.LPAREN, '(', pos))
                self.advance()
            elif self.current_char == ')':
                tokens.append(Token(TokenType.RPAREN, ')', pos))
                self.advance()
            elif self.current_char == ',':
                tokens.append(Token(TokenType.COMMA, ',', pos))
                self.advance()
            else:
                raise LexerError(
                    f"Invalid character at position {pos}: '{self.current_char}'"
                )
        
        tokens.append(Token(TokenType.EOF, None, self.position))
        return tokens
