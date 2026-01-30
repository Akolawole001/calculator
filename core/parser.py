"""
Parser for converting tokens into an Abstract Syntax Tree.
Implements operator precedence and validates syntax.
"""

from typing import Optional
from calculator.core.lexer import Token, TokenType, LexerError, Lexer
from calculator.core.ast import (
    ASTNode, NumberNode, BinaryOpNode, UnaryOpNode,
    FunctionCallNode, ConstantNode
)


class ParserError(Exception):
    """Raised when parser encounters invalid syntax."""
    pass


class Parser:
    """
    Recursive descent parser for calculator expressions.
    
    Grammar:
        expression   : term ((PLUS | MINUS) term)*
        term         : factor ((MULTIPLY | DIVIDE) factor)*
        factor       : power
        power        : unary (POWER unary)*
        unary        : (PLUS | MINUS) unary | primary
        primary      : NUMBER | IDENTIFIER | function_call | constant | LPAREN expression RPAREN
        function_call: IDENTIFIER LPAREN args RPAREN
        args         : expression (COMMA expression)*
    """
    
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0
        self.current_token = self.tokens[0] if tokens else None
        self.depth = 0  # Track recursion depth for security
        self.max_depth = 100  # Maximum allowed depth
    
    def advance(self) -> None:
        """Move to the next token."""
        self.position += 1
        if self.position < len(self.tokens):
            self.current_token = self.tokens[self.position]
        else:
            self.current_token = None
    
    def check_depth(self) -> None:
        """Check if recursion depth exceeds limit."""
        if self.depth > self.max_depth:
            raise ParserError(f"Expression too deeply nested (max depth: {self.max_depth})")
    
    def expect(self, token_type: TokenType) -> Token:
        """Expect a specific token type and advance."""
        if self.current_token is None or self.current_token.type != token_type:
            raise ParserError(
                f"Expected {token_type.name}, got {self.current_token.type.name if self.current_token else 'EOF'}"
            )
        token = self.current_token
        self.advance()
        return token
    
    def parse(self) -> ASTNode:
        """Parse the token stream into an AST."""
        if not self.tokens or self.current_token.type == TokenType.EOF:
            raise ParserError("Empty expression")
        
        ast = self.expression()
        
        # Ensure we've consumed all tokens except EOF
        if self.current_token.type != TokenType.EOF:
            raise ParserError(f"Unexpected token: {self.current_token}")
        
        return ast
    
    def expression(self) -> ASTNode:
        """Parse an expression: term ((PLUS | MINUS) term)*"""
        self.depth += 1
        self.check_depth()
        
        node = self.term()
        
        while self.current_token and self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            op = self.current_token.value
            self.advance()
            right = self.term()
            node = BinaryOpNode(node, op, right)
        
        self.depth -= 1
        return node
    
    def term(self) -> ASTNode:
        """Parse a term: factor ((MULTIPLY | DIVIDE) factor)*"""
        self.depth += 1
        self.check_depth()
        
        node = self.factor()
        
        while self.current_token and self.current_token.type in (TokenType.MULTIPLY, TokenType.DIVIDE):
            op = self.current_token.value
            self.advance()
            right = self.factor()
            node = BinaryOpNode(node, op, right)
        
        self.depth -= 1
        return node
    
    def factor(self) -> ASTNode:
        """Parse a factor: power"""
        return self.power()
    
    def power(self) -> ASTNode:
        """Parse power: unary (POWER unary)*"""
        self.depth += 1
        self.check_depth()
        
        node = self.unary()
        
        # Right associative
        if self.current_token and self.current_token.type == TokenType.POWER:
            self.advance()
            right = self.power()  # Right associative recursion
            node = BinaryOpNode(node, '^', right)
        
        self.depth -= 1
        return node
    
    def unary(self) -> ASTNode:
        """Parse unary: (PLUS | MINUS) unary | primary"""
        self.depth += 1
        self.check_depth()
        
        if self.current_token and self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            op = self.current_token.value
            self.advance()
            operand = self.unary()
            self.depth -= 1
            return UnaryOpNode(op, operand)
        
        self.depth -= 1
        return self.primary()
    
    def primary(self) -> ASTNode:
        """Parse primary: NUMBER | IDENTIFIER | function_call | LPAREN expression RPAREN"""
        self.depth += 1
        self.check_depth()
        
        token = self.current_token
        
        if token.type == TokenType.NUMBER:
            self.advance()
            self.depth -= 1
            return NumberNode(token.value)
        
        if token.type == TokenType.IDENTIFIER:
            # Look ahead to see if it's a function call
            if self.position + 1 < len(self.tokens) and self.tokens[self.position + 1].type == TokenType.LPAREN:
                self.depth -= 1
                return self.function_call()
            else:
                # It's a constant
                self.advance()
                self.depth -= 1
                return ConstantNode(token.value)
        
        if token.type == TokenType.LPAREN:
            self.advance()
            node = self.expression()
            self.expect(TokenType.RPAREN)
            self.depth -= 1
            return node
        
        raise ParserError(f"Unexpected token: {token}")
    
    def function_call(self) -> FunctionCallNode:
        """Parse function_call: IDENTIFIER LPAREN args RPAREN"""
        name_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.LPAREN)
        
        args = []
        if self.current_token.type != TokenType.RPAREN:
            args = self.args()
        
        self.expect(TokenType.RPAREN)
        return FunctionCallNode(name_token.value, args)
    
    def args(self) -> list[ASTNode]:
        """Parse args: expression (COMMA expression)*"""
        args = [self.expression()]
        
        while self.current_token and self.current_token.type == TokenType.COMMA:
            self.advance()
            args.append(self.expression())
        
        return args


def parse_expression(text: str) -> ASTNode:
    """Convenience function to parse an expression from text."""
    lexer = Lexer(text)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse()
