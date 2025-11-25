"""Unit tests for utils module"""

import pytest
from src.utils import is_prime, factorial, format_number


class TestUtils:
    """Test cases for utility functions"""
    
    def test_is_prime(self):
        """Test prime number detection"""
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(17) is True
        assert is_prime(4) is False
        assert is_prime(1) is False
        assert is_prime(0) is False
        assert is_prime(-5) is False
    
    def test_factorial(self):
        """Test factorial calculation"""
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(5) == 120
        
    def test_factorial_negative(self):
        """Test factorial of negative number raises exception"""
        with pytest.raises(ValueError):
            factorial(-1)
    
    def test_format_number(self):
        """Test number formatting"""
        assert format_number(3.14159) == "3.14"
        assert format_number(3.14159, 3) == "3.142"
        assert format_number(10) == "10.00"
