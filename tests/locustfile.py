"""Locust performance test file"""

from locust import HttpUser, task, between
import json


class CalculatorUser(HttpUser):
    """Simulated user for calculator API performance testing"""
    
    wait_time = between(1, 3)
    
    def on_start(self):
        """Called when a simulated user starts"""
        pass
    
    @task(3)
    def test_basic_operations(self):
        """Test basic arithmetic operations"""
        # Simulate API calls for calculator operations
        operations = [
            {"operation": "add", "a": 10, "b": 5},
            {"operation": "multiply", "a": 3, "b": 7},
            {"operation": "divide", "a": 20, "b": 4},
        ]
        
        for op in operations:
            # This would be actual HTTP requests in a real API test
            # For demo purposes, we simulate response time
            with self.client.post("/calculate", 
                                json=op, 
                                catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                else:
                    response.failure(f"Got status code {response.status_code}")
    
    @task(1) 
    def test_complex_calculation(self):
        """Test complex calculation workflow"""
        payload = {
            "operations": [
                {"operation": "add", "a": 2, "b": 3},
                {"operation": "power", "a": "result", "b": 2},
                {"operation": "sqrt", "a": "result"}
            ]
        }
        
        with self.client.post("/complex_calculate",
                            json=payload,
                            catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Complex calculation failed")
