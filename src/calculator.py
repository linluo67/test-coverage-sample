"""Calculator module with basic arithmetic operations"""

import numpy as np
from typing import Union, List


class Calculator:
    """A simple calculator class"""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract two numbers"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Divide two numbers"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, base: float, exponent: float) -> float:
        """Calculate base to the power of exponent"""
        return base ** exponent
    
    def sqrt(self, x: float) -> float:
        """Calculate square root"""
        if x < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return np.sqrt(x)
    
    def calculate_statistics(self, numbers: List[float]) -> dict:
        """Calculate basic statistics for a list of numbers"""
        if not numbers:
            raise ValueError("Cannot calculate statistics for empty list")
        
        return {
            "mean": np.mean(numbers),
            "median": np.median(numbers),
            "std": np.std(numbers),
            "min": min(numbers),
            "max": max(numbers),
        }
