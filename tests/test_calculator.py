"""Unit tests for calculator module"""

import pytest
from src.calculator import Calculator


class TestCalculator:
    """Test cases for Calculator class"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.calc = Calculator()
    
    def test_add(self):
        """Test addition operation"""
        assert self.calc.add(2, 3) == 5
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0
    
    def test_subtract(self):
        """Test subtraction operation"""
        assert self.calc.subtract(5, 3) == 2
        assert self.calc.subtract(1, 1) == 0
        assert self.calc.subtract(-1, -1) == 0
    
    def test_multiply(self):
        """Test multiplication operation"""
        assert self.calc.multiply(3, 4) == 12
        assert self.calc.multiply(0, 5) == 0
        assert self.calc.multiply(-2, 3) == -6
    
    def test_divide(self):
        """Test division operation"""
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(1, 1) == 1
        
    def test_divide_by_zero(self):
        """Test division by zero raises exception"""
        with pytest.raises(ValueError):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """Test power operation"""
        assert self.calc.power(2, 3) == 8
        assert self.calc.power(5, 0) == 1
    
    def test_sqrt(self):
        """Test square root operation"""
        assert self.calc.sqrt(4) == 2
        assert self.calc.sqrt(0) == 0
        
    def test_sqrt_negative(self):
        """Test square root of negative number raises exception"""
        with pytest.raises(ValueError):
            self.calc.sqrt(-1)
    
    def test_calculate_statistics(self):
        """Test statistics calculation"""
        numbers = [1, 2, 3, 4, 5]
        stats = self.calc.calculate_statistics(numbers)
        
        assert stats["mean"] == 3.0
        assert stats["median"] == 3.0
        assert stats["min"] == 1
        assert stats["max"] == 5
    
    def test_calculate_statistics_empty_list(self):
        """Test statistics calculation with empty list raises exception"""
        with pytest.raises(ValueError):
            self.calc.calculate_statistics([])
