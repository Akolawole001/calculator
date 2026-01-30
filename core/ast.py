"""
Abstract Syntax Tree node definitions for the calculator.
Each node type represents a different kind of expression.
"""

from abc import ABC, abstractmethod
from typing import Any


class ASTNode(ABC):
    """Base class for all AST nodes."""
    
    @abstractmethod
    def __repr__(self) -> str:
        pass


class NumberNode(ASTNode):
    """Represents a numeric literal."""
    
    def __init__(self, value: float):
        self.value = value
    
    def __repr__(self) -> str:
        return f"NumberNode({self.value})"


class BinaryOpNode(ASTNode):
    """Represents a binary operation (e.g., +, -, *, /, ^)."""
    
    def __init__(self, left: ASTNode, operator: str, right: ASTNode):
        self.left = left
        self.operator = operator
        self.right = right
    
    def __repr__(self) -> str:
        return f"BinaryOpNode({self.left} {self.operator} {self.right})"


class UnaryOpNode(ASTNode):
    """Represents a unary operation (e.g., -, +)."""
    
    def __init__(self, operator: str, operand: ASTNode):
        self.operator = operator
        self.operand = operand
    
    def __repr__(self) -> str:
        return f"UnaryOpNode({self.operator}{self.operand})"


class FunctionCallNode(ASTNode):
    """Represents a function call (e.g., sin(x), log(x))."""
    
    def __init__(self, name: str, args: list[ASTNode]):
        self.name = name
        self.args = args
    
    def __repr__(self) -> str:
        args_repr = ", ".join(str(arg) for arg in self.args)
        return f"FunctionCallNode({self.name}({args_repr}))"


class ConstantNode(ASTNode):
    """Represents a mathematical constant (e.g., pi, e)."""
    
    def __init__(self, name: str):
        self.name = name
    
    def __repr__(self) -> str:
        return f"ConstantNode({self.name})"
