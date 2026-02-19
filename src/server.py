"""
MCP Server with mathematical factorial tools.
"""
import math
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("Factorial Calculator")


def calculate_factorial(n: int) -> int:
    """
    Helper function to calculate factorial of n.
    
    Args:
        n: Non-negative integer
        
    Returns:
        The factorial of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


@mcp.tool()
def factorial_value(n: int) -> int:
    """
    Calculate and return the exact value of n! (factorial of n).
    
    Args:
        n: A non-negative integer
        
    Returns:
        The exact factorial value of n
        
    Example:
        factorial_value(5) returns 120
        factorial_value(10) returns 3628800
    """
    try:
        result = calculate_factorial(n)
        return result
    except ValueError as e:
        raise ValueError(f"Error calculating factorial: {str(e)}")


@mcp.tool()
def factorial_digits(n: int) -> int:
    """
    Return the number of decimal digits in n! (factorial of n).
    This is useful when the factorial is too large to display in full.
    
    Args:
        n: A non-negative integer
        
    Returns:
        The number of digits in the factorial of n
        
    Example:
        factorial_digits(5) returns 3 (because 5! = 120 has 3 digits)
        factorial_digits(100) returns 158 (because 100! has 158 digits)
    """
    try:
        result = calculate_factorial(n)
        # Convert to string and count digits
        num_digits = len(str(result))
        return num_digits
    except ValueError as e:
        raise ValueError(f"Error calculating factorial digits: {str(e)}")


if __name__ == "__main__":
    # Run the MCP server
    mcp.run()

# Made with Bob
