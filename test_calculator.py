#!/usr/bin/env python3
"""
Quick test to verify calculator is working.
"""

from calculator.core.parser import parse_expression
from calculator.core.evaluator import evaluate_expression

def test_calculator():
    """Test basic calculator functionality."""
    
    print("=" * 60)
    print("CALCULATOR VERIFICATION TEST")
    print("=" * 60)
    
    test_cases = [
        ("2 + 2", 4.0),
        ("10 - 3", 7.0),
        ("4 * 5", 20.0),
        ("20 / 4", 5.0),
        ("2 ^ 3", 8.0),
        ("sqrt(16)", 4.0),
        ("log10(100)", 2.0),
    ]
    
    passed = 0
    failed = 0
    
    for expr, expected in test_cases:
        try:
            result = evaluate_expression(parse_expression(expr))
            if abs(result - expected) < 1e-9:
                print(f"✓ {expr:20s} = {result} (expected {expected})")
                passed += 1
            else:
                print(f"✗ {expr:20s} = {result} (expected {expected})")
                failed += 1
        except Exception as e:
            print(f"✗ {expr:20s} ERROR: {e}")
            failed += 1
    
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("\n✅ Calculator is working correctly!")
        return True
    else:
        print(f"\n❌ {failed} test(s) failed")
        return False

if __name__ == "__main__":
    success = test_calculator()
    exit(0 if success else 1)
