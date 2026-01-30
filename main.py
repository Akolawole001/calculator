#!/usr/bin/env python3
"""
Main entry point for the scientific calculator.
"""

import sys
from calculator.cli.repl import start_repl


def main():
    """Main function."""
    try:
        start_repl()
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
