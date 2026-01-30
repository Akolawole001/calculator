"""
REPL (Read-Eval-Print Loop) interface for the calculator.
Handles user interaction in the terminal.
"""

import sys
from calculator.core.lexer import Lexer, LexerError
from calculator.core.parser import Parser, ParserError
from calculator.core.evaluator import Evaluator, EvaluationError
from calculator.security.limits import sanitize_input, SecurityError, safe_execute
from calculator.mathlib import trig


class REPL:
    """Interactive calculator REPL."""
    
    def __init__(self):
        self.evaluator = Evaluator()
        self.running = False
        self.angle_mode = 'radians'
    
    def print_welcome(self) -> None:
        """Print welcome message."""
        print("╔════════════════════════════════════════════════════════════╗")
        print("║        Scientific Calculator - Terminal Edition            ║")
        print("║                Production-Grade v1.0                       ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print()
        print("Features:")
        print("  • Basic arithmetic: +, -, *, /, ^")
        print("  • Functions: sin, cos, tan, log, ln, sqrt, etc.")
        print("  • Constants: pi, e, tau, phi")
        print("  • Angle mode: radians (default) or degrees")
        print()
        print("Commands:")
        print("  help       - Show this help message")
        print("  functions  - List all available functions")
        print("  constants  - List all available constants")
        print("  radians    - Switch to radians mode")
        print("  degrees    - Switch to degrees mode")
        print("  mode       - Show current angle mode")
        print("  quit/exit  - Exit calculator")
        print()
    
    def print_help(self) -> None:
        """Print help message."""
        print("\nCalculator Help:")
        print("  Examples:")
        print("    2 + 2")
        print("    sin(pi/2)")
        print("    log10(100)")
        print("    sqrt(16) + 3^2")
        print("    (1 + 2) * 3")
        print()
    
    def list_functions(self) -> None:
        """List all available functions."""
        from calculator.core.evaluator import ALLOWED_FUNCTIONS
        
        print("\nAvailable Functions:")
        funcs = sorted(ALLOWED_FUNCTIONS.keys())
        
        categories = {
            'Arithmetic': ['sqrt', 'abs', 'floor', 'ceil', 'round'],
            'Trigonometric': ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2'],
            'Hyperbolic': ['sinh', 'cosh', 'tanh', 'asinh', 'acosh', 'atanh'],
            'Logarithmic': ['log', 'ln', 'log10', 'log2', 'exp'],
        }
        
        for category, func_list in categories.items():
            available = [f for f in func_list if f in funcs]
            if available:
                print(f"\n  {category}:")
                print(f"    {', '.join(available)}")
        print()
    
    def list_constants(self) -> None:
        """List all available constants."""
        from calculator.mathlib.constants import list_constants
        
        print("\nAvailable Constants:")
        print(f"  {', '.join(list_constants())}")
        print()
    
    def handle_command(self, command: str) -> bool:
        """
        Handle special commands.
        
        Returns:
            True if command was handled, False otherwise
        """
        cmd = command.lower().strip()
        
        if cmd in ('quit', 'exit', 'q'):
            print("Goodbye!")
            return True
        
        if cmd == 'help':
            self.print_help()
            return True
        
        if cmd == 'functions':
            self.list_functions()
            return True
        
        if cmd == 'constants':
            self.list_constants()
            return True
        
        if cmd == 'radians':
            trig.set_angle_mode('radians')
            self.angle_mode = 'radians'
            print("Angle mode: radians")
            return True
        
        if cmd == 'degrees':
            trig.set_angle_mode('degrees')
            self.angle_mode = 'degrees'
            print("Angle mode: degrees")
            return True
        
        if cmd == 'mode':
            print(f"Current angle mode: {self.angle_mode}")
            return True
        
        return False
    
    def evaluate_expression(self, expression: str) -> None:
        """Evaluate and print result of an expression."""
        try:
            # Sanitize input
            expression = sanitize_input(expression)
            
            if not expression:
                return
            
            # Lexing
            lexer = Lexer(expression)
            tokens = lexer.tokenize()
            
            # Parsing
            parser = Parser(tokens)
            ast = parser.parse()
            
            # Evaluation with timeout protection
            result = safe_execute(self.evaluator.evaluate, ast)
            
            # Display result
            print(f"  = {result}")
            
        except (LexerError, ParserError) as e:
            print(f"Syntax error: {e}")
        except EvaluationError as e:
            print(f"Evaluation error: {e}")
        except SecurityError as e:
            print(f"Security error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
            print("Please report this issue if it persists.")
    
    def run(self) -> None:
        """Run the REPL."""
        self.print_welcome()
        self.running = True
        
        try:
            while self.running:
                try:
                    # Read input
                    expression = input("calc> ").strip()
                    
                    if not expression:
                        continue
                    
                    # Handle commands
                    if self.handle_command(expression):
                        if expression.lower() in ('quit', 'exit', 'q'):
                            break
                        continue
                    
                    # Evaluate expression
                    self.evaluate_expression(expression)
                    
                except KeyboardInterrupt:
                    print("\n(Press Ctrl+D or type 'quit' to exit)")
                    continue
                except EOFError:
                    print("\nGoodbye!")
                    break
        
        finally:
            self.running = False


def start_repl() -> None:
    """Start the calculator REPL."""
    repl = REPL()
    repl.run()
