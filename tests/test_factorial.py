"""
Tests for factorial tools.
"""
import pytest
from src.server import factorial_value, factorial_digits, calculate_factorial


class TestFactorialHelper:
    """Tests for the helper function."""
    
    def test_calculate_factorial_zero(self):
        """Test factorial of 0."""
        assert calculate_factorial(0) == 1
    
    def test_calculate_factorial_positive(self):
        """Test factorial of positive numbers."""
        assert calculate_factorial(1) == 1
        assert calculate_factorial(5) == 120
        assert calculate_factorial(10) == 3628800
    
    def test_calculate_factorial_negative(self):
        """Test factorial of negative number raises error."""
        with pytest.raises(ValueError):
            calculate_factorial(-1)


class TestFactorialValue:
    """Tests for factorial_value tool."""
    
    def test_factorial_value_small(self):
        """Test factorial value for small numbers."""
        assert factorial_value(0) == 1
        assert factorial_value(1) == 1
        assert factorial_value(5) == 120
        assert factorial_value(10) == 3628800
    
    def test_factorial_value_large(self):
        """Test factorial value for larger numbers."""
        result = factorial_value(20)
        assert result == 2432902008176640000
    
    def test_factorial_value_negative(self):
        """Test factorial value with negative input."""
        with pytest.raises(ValueError):
            factorial_value(-5)


class TestFactorialDigits:
    """Tests for factorial_digits tool."""
    
    def test_factorial_digits_small(self):
        """Test digit count for small factorials."""
        assert factorial_digits(0) == 1  # 0! = 1 (1 digit)
        assert factorial_digits(1) == 1  # 1! = 1 (1 digit)
        assert factorial_digits(5) == 3  # 5! = 120 (3 digits)
        assert factorial_digits(10) == 7  # 10! = 3628800 (7 digits)
    
    def test_factorial_digits_large(self):
        """Test digit count for large factorials."""
        # 100! has 158 digits
        assert factorial_digits(100) == 158
    
    def test_factorial_digits_negative(self):
        """Test factorial digits with negative input."""
        with pytest.raises(ValueError):
            factorial_digits(-5)

# Made with Bob
