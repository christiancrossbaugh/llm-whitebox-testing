import pytest
import sys
import os
import tempfile
from textwrap import dedent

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
    test_content = "Line 1\nLine 2\nLine 3 with words\n\nLast line"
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
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write("test content")
        test_file = f.name
    
    try:
        results = process_text_file(test_file, ['invalid_op'])
        assert results['invalid_operation_invalid_op'] is None
    finally:
        os.unlink(test_file)