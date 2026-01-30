"""
Evaluator for computing results from Abstract Syntax Trees.
"""

from typing import Any
from calculator.core.ast import (
    ASTNode, NumberNode, BinaryOpNode, UnaryOpNode,
    FunctionCallNode, ConstantNode
)
from calculator.mathlib import arithmetic, trig, logs, constants


class EvaluationError(Exception):
    """Raised when evaluation encounters an error."""
    pass


# Whitelist of allowed functions
ALLOWED_FUNCTIONS = {
    # Arithmetic
    'sqrt': arithmetic.sqrt,
    'abs': arithmetic.abs_value,
    'floor': arithmetic.floor,
    'ceil': arithmetic.ceil,
    'round': arithmetic.round_value,
    
    # Trigonometric
    'sin': trig.sin,
    'cos': trig.cos,
    'tan': trig.tan,
    'asin': trig.asin,
    'acos': trig.acos,
    'atan': trig.atan,
    'atan2': trig.atan2,
    
    # Hyperbolic
    'sinh': trig.sinh,
    'cosh': trig.cosh,
    'tanh': trig.tanh,
    'asinh': trig.asinh,
    'acosh': trig.acosh,
    'atanh': trig.atanh,
    
    # Logarithmic
    'log': logs.log,
    'ln': logs.ln,
    'log10': logs.log10,
    'log2': logs.log2,
    'exp': logs.exp,
}


class Evaluator:
    """
    Evaluates AST nodes to compute results.
    Enforces safety checks and handles errors gracefully.
    """
    
    def __init__(self):
        self.depth = 0
        self.max_depth = 1000  # Safety limit for recursion
    
    def evaluate(self, node: ASTNode) -> float:
        """
        Evaluate an AST node.
        
        Args:
            node: The AST node to evaluate
        
        Returns:
            The computed result
        
        Raises:
            EvaluationError: If evaluation fails
        """
        self.depth += 1
        if self.depth > self.max_depth:
            raise EvaluationError(f"Evaluation too deeply nested (max: {self.max_depth})")
        
        try:
            if isinstance(node, NumberNode):
                result = self._evaluate_number(node)
            elif isinstance(node, BinaryOpNode):
                result = self._evaluate_binary_op(node)
            elif isinstance(node, UnaryOpNode):
                result = self._evaluate_unary_op(node)
            elif isinstance(node, FunctionCallNode):
                result = self._evaluate_function_call(node)
            elif isinstance(node, ConstantNode):
                result = self._evaluate_constant(node)
            else:
                raise EvaluationError(f"Unknown node type: {type(node)}")
            
            self.depth -= 1
            return result
        except (ValueError, ZeroDivisionError, OverflowError) as e:
            self.depth -= 1
            raise EvaluationError(str(e)) from e
    
    def _evaluate_number(self, node: NumberNode) -> float:
        """Evaluate a number node."""
        return node.value
    
    def _evaluate_binary_op(self, node: BinaryOpNode) -> float:
        """Evaluate a binary operation."""
        left = self.evaluate(node.left)
        right = self.evaluate(node.right)
        
        if node.operator == '+':
            return arithmetic.add(left, right)
        elif node.operator == '-':
            return arithmetic.subtract(left, right)
        elif node.operator == '*':
            return arithmetic.multiply(left, right)
        elif node.operator == '/':
            return arithmetic.divide(left, right)
        elif node.operator == '^':
            return arithmetic.power(left, right)
        else:
            raise EvaluationError(f"Unknown operator: {node.operator}")
    
    def _evaluate_unary_op(self, node: UnaryOpNode) -> float:
        """Evaluate a unary operation."""
        operand = self.evaluate(node.operand)
        
        if node.operator == '+':
            return operand
        elif node.operator == '-':
            return -operand
        else:
            raise EvaluationError(f"Unknown unary operator: {node.operator}")
    
    def _evaluate_function_call(self, node: FunctionCallNode) -> float:
        """Evaluate a function call."""
        func_name = node.name.lower()
        
        # Check if function is allowed
        if func_name not in ALLOWED_FUNCTIONS:
            raise EvaluationError(
                f"Unknown or disallowed function: {node.name}. "
                f"Available functions: {', '.join(sorted(ALLOWED_FUNCTIONS.keys()))}"
            )
        
        # Evaluate arguments
        args = [self.evaluate(arg) for arg in node.args]
        
        # Get the function
        func = ALLOWED_FUNCTIONS[func_name]
        
        # Call the function with arguments
        try:
            return func(*args)
        except TypeError as e:
            # Wrong number of arguments
            raise EvaluationError(
                f"Invalid arguments for {node.name}: {e}"
            ) from e
    
    def _evaluate_constant(self, node: ConstantNode) -> float:
        """Evaluate a constant."""
        try:
            return constants.get_constant(node.name)
        except ValueError as e:
            raise EvaluationError(
                f"Unknown constant: {node.name}. "
                f"Available constants: {', '.join(constants.list_constants())}"
            ) from e


def evaluate_expression(node: ASTNode) -> float:
    """Convenience function to evaluate an AST."""
    evaluator = Evaluator()
    return evaluator.evaluate(node)
