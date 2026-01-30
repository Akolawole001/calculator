#!/usr/bin/env python3
"""
Quick launcher script for the calculator.
Usage: ./calc.py
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from calculator.cli.repl import start_repl

if __name__ == "__main__":
    start_repl()
