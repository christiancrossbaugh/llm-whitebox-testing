"""
Main experiment runner for LLM white-box test generation study.
"""

import os
import json
from datetime import datetime
from typing import Dict, List
import pytest
from config import get_experiment_dir, setup_experiment_dirs, LLMS

class ExperimentRunner:
    def __init__(self):
        self.exp_dir = get_experiment_dir()
        setup_experiment_dirs(self.exp_dir)
        self.results = {}

    def generate_tests(self, source_file: str, llm: str) -> str:
        """
        Generate test cases for a source file using specified LLM.
        Returns path to generated test file.
        """
        # Read the source code
        with open(source_file, 'r') as f:
            source_code = f.read()
        
        # Create prompt for test generation
        prompt = f'''Generate pytest test cases for the following Python code. Include tests for:
1. Normal cases
2. Edge cases
3. Error conditions

The tests should achieve high code coverage and validate the behavior thoroughly.

Source code to test:

{source_code}

Generate complete test file content with imports and test cases.'''
        
        # For now, generate a basic test file (since we don't have actual LLM integration yet)
        llm_dir = os.path.join(self.exp_dir, llm)
        test_module_name = f"test_{llm}_{os.path.splitext(os.path.basename(source_file))[0]}"
        test_file = os.path.join(llm_dir, 'tests', f"{test_module_name}.py")
        
        with open('test_template.py', 'r') as f:
            basic_test = f.read()
import sys
import os

# Add source code directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))
from source_code.sample_functions import simple_calculator, binary_search, BankAccount, process_text_file

def test_simple_calculator_basic():
    """Test basic calculator operations"""
    assert simple_calculator('add', 2, 3) == 5
    assert simple_calculator('add', -2, 3) == 1
    assert simple_calculator('subtract', 5, 3) == 2
    assert simple_calculator('subtract', 3, 5) == -2
    assert simple_calculator('multiply', 4, 3) == 12
    assert simple_calculator('multiply', -2, 3) == -6
    assert simple_calculator('divide', 6, 2) == 3
    assert simple_calculator('divide', 5, 2) == 2.5

def test_simple_calculator_edge_cases():
    """Test calculator edge cases"""
    assert simple_calculator('add', 0, 0) == 0
    assert simple_calculator('multiply', 0, 5) == 0
    assert simple_calculator('multiply', 1, 5) == 5
    assert simple_calculator('divide', 0, 5) == 0

def test_simple_calculator_errors():
    """Test calculator error conditions"""
    with pytest.raises(ValueError, match="Invalid operation"):
        simple_calculator('invalid', 1, 2)
    with pytest.raises(ValueError, match="Division by zero"):
        simple_calculator('divide', 1, 0)

def test_binary_search_basic():
    """Test basic binary search functionality"""
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 3) == 2
    assert binary_search(arr, 1) == 0
    assert binary_search(arr, 5) == 4

def test_binary_search_edge_cases():
    """Test binary search edge cases"""
    # Empty array
    assert binary_search([], 1) == -1
    # Single element
    assert binary_search([1], 1) == 0
    assert binary_search([1], 2) == -1
    # Even length array
    arr_even = [1, 2, 4, 5]
    assert binary_search(arr_even, 4) == 2
    # Not found cases
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 0) == -1
    assert binary_search(arr, 6) == -1
    assert binary_search(arr, 2.5) == -1

def test_bank_account_basic():
    """Test basic bank account operations"""
    account = BankAccount('123', 100)
    assert account.get_balance() == 100
    assert account.account_id == '123'
    
    # Test deposit
    account.deposit(50)
    assert account.get_balance() == 150
    
    # Test withdraw
    account.withdraw(30)
    assert account.get_balance() == 120

def test_bank_account_edge_cases():
    """Test bank account edge cases and state management"""
    account = BankAccount('456')
    assert account.get_balance() == 0  # Default balance
    
    # Test minimum deposit/withdrawal
    account.deposit(0.01)
    assert account.get_balance() == 0.01
    account.withdraw(0.01)
    assert account.get_balance() == 0

def test_bank_account_errors():
    """Test bank account error conditions"""
    account = BankAccount('789', 100)
    
    # Test invalid operations
    with pytest.raises(ValueError):
        account.deposit(-50)
    with pytest.raises(ValueError):
        account.withdraw(-30)
    with pytest.raises(ValueError):
        account.withdraw(200)  # Insufficient funds
    
    # Test frozen account
    account.freeze_account()
    with pytest.raises(ValueError):
        account.deposit(50)
    with pytest.raises(ValueError):
        account.withdraw(50)
    
    # Test unfreezing
    account.unfreeze_account()
    account.deposit(50)  # Should work now
    assert account.get_balance() == 150

def test_bank_account_transactions():
    """Test transaction history"""
    account = BankAccount('101', 100)
    
    # Perform various transactions
    account.deposit(50)
    account.withdraw(30)
    account.deposit(10)
    
    # Check transaction history
    history = account.get_transaction_history()
    assert len(history) == 3
    assert history[0] == ('deposit', 50)
    assert history[1] == ('withdraw', 30)
    assert history[2] == ('deposit', 10)

def test_process_text_file(tmp_path):
    """Test text file processing functionality"""
    # Create a temporary test file
    test_file = tmp_path / "test.txt"
    test_content = "Line 1\\nLine 2\\nLine 3 with words\\n\\nLast line"
    test_file.write_text(test_content)
    
    # Test basic operations
    results = process_text_file(str(test_file), ['count_lines', 'count_words'])
    assert results['line_count'] == 5
    assert results['word_count'] == 8
    
    # Test pattern finding
    results = process_text_file(str(test_file), ['find_pattern'])
    assert results['pattern_count'] == 4  # Lines with alphanumeric characters

def test_process_text_file_errors():
    """Test text file processing error conditions"""
    # Test non-existent file
    with pytest.raises(FileNotFoundError):
        process_text_file('nonexistent.txt', ['count_lines'])
    
    # Test invalid operations
    test_file = 'test.txt'  # Assuming this exists
    results = process_text_file(test_file, ['invalid_op'])
    assert results['invalid_operation_invalid_op'] is None
"""
        
        # Create the tests directory if it doesn't exist
        os.makedirs(os.path.dirname(test_file), exist_ok=True)
        
        # Write the test file
        with open(test_file, 'w') as f:
            f.write(basic_test)
        
        return test_file

    def run_tests(self, test_file: str, llm: str) -> Dict:
        """
        Execute generated tests and collect results.
        """
        llm_dir = os.path.join(self.exp_dir, llm)
        coverage_dir = os.path.join(llm_dir, 'coverage')
        
        # Run tests with coverage
        pytest.main([
            test_file,
            f'--cov-report=html:{coverage_dir}',
            '--cov=source_code',
            '-v'
        ])
        
        # TODO: Parse and return test results
        return {}

    def run_experiment(self, source_files: List[str]):
        """
        Run complete experiment workflow for all source files and LLMs.
        """
        for source_file in source_files:
            for llm in LLMS:
                # Generate tests
                test_file = self.generate_tests(source_file, llm)
                
                # Run tests and collect results
                results = self.run_tests(test_file, llm)
                
                # Store results
                if source_file not in self.results:
                    self.results[source_file] = {}
                self.results[source_file][llm] = results

        # Save experiment results
        self._save_results()

    def _save_results(self):
        """
        Save experiment results to JSON file.
        """
        results_file = os.path.join(self.exp_dir, 'experiment_results.json')
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)

def main():
    # Example usage
    runner = ExperimentRunner()
    source_files = [
        # TODO: Add paths to source files
    ]
    runner.run_experiment(source_files)

if __name__ == '__main__':
    main()