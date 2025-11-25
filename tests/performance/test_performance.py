"""Performance tests using pytest-benchmark"""

import pytest
import time
from src.calculator import Calculator
from src.utils import is_prime, factorial


class TestPerformance:
    """Performance test cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.calc = Calculator()
    
    @pytest.mark.performance
    def test_add_performance(self, benchmark):
        """Benchmark addition operation"""
        result = benchmark(self.calc.add, 100, 200)
        assert result == 300
    
    @pytest.mark.performance  
    def test_statistics_performance(self, benchmark):
        """Benchmark statistics calculation on large dataset"""
        large_dataset = list(range(1000))
        result = benchmark(self.calc.calculate_statistics, large_dataset)
        assert result["mean"] == 499.5
    
    @pytest.mark.performance
    def test_prime_check_performance(self, benchmark):
        """Benchmark prime number checking"""
        result = benchmark(is_prime, 97)  # Large prime number
        assert result is True
    
    def test_factorial_large_number(self):
        """Test factorial calculation time for reasonable size"""
        start_time = time.time()
        result = factorial(10)
        end_time = time.time()
        
        assert result == 3628800
        assert end_time - start_time < 0.1  # Should complete in less than 0.1s
