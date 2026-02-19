"""
Demo script showing the factorial tools in action.
"""
import sys
sys.path.insert(0, '..')

from src.server import factorial_value, factorial_digits


def main():
    """Demonstrate the factorial tools."""
    print("=" * 60)
    print("Factorial Calculator Demo")
    print("=" * 60)
    
    # Test cases
    test_values = [0, 1, 5, 10, 20, 50, 100]
    
    print("\n1. FACTORIAL VALUES (for smaller numbers)")
    print("-" * 60)
    for n in test_values[:5]:  # Only show first 5 to avoid huge numbers
        value = factorial_value(n)
        print(f"  {n}! = {value:,}")
    
    print("\n2. FACTORIAL DIGIT COUNTS (useful for large numbers)")
    print("-" * 60)
    for n in test_values:
        digits = factorial_digits(n)
        print(f"  {n}! has {digits:,} digits")
    
    print("\n3. COMPARISON: Large Factorials")
    print("-" * 60)
    large_numbers = [100, 500, 1000]
    for n in large_numbers:
        digits = factorial_digits(n)
        print(f"  {n}! has {digits:,} digits")
        if n == 100:
            # Show actual value for 100! as example
            value = factorial_value(n)
            value_str = str(value)
            print(f"     First 50 digits: {value_str[:50]}...")
            print(f"     Last 50 digits:  ...{value_str[-50:]}")
    
    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

# Made with Bob
