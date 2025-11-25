"""Integration tests for calculator"""

import pytest
from src.calculator import Calculator
from src.utils import format_number


class TestCalculatorIntegration:
    """Integration test cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.calc = Calculator()
    
    def test_complex_calculation_workflow(self):
        """Test a complex calculation workflow"""
        # Calculate (2 + 3) * 4 / 2 = 10
        step1 = self.calc.add(2, 3)  # 5
        step2 = self.calc.multiply(step1, 4)  # 20
        result = self.calc.divide(step2, 2)  # 10
        
        assert result == 10
    
    def test_statistics_with_formatting(self):
        """Test statistics calculation with number formatting"""
        numbers = [1.123, 2.456, 3.789]
        stats = self.calc.calculate_statistics(numbers)
        
        formatted_mean = format_number(stats["mean"], 2)
        assert formatted_mean == "2.46"
    
    @pytest.mark.integration
    def test_mathematical_operations_chain(self):
        """Test chaining multiple mathematical operations"""
        x = 16
        # Calculate sqrt(x) + 2^3
        sqrt_result = self.calc.sqrt(x)  # 4
        power_result = self.calc.power(2, 3)  # 8
        final_result = self.calc.add(sqrt_result, power_result)  # 12
        
        assert final_result == 12
