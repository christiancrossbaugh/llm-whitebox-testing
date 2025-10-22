import pytest
from source_code.sample_functions import simple_calculator, binary_search, BankAccount, process_text_file

def test_simple_calculator_basic():
    assert simple_calculator('add', 2, 3) == 5
    assert simple_calculator('subtract', 5, 3) == 2
    assert simple_calculator('multiply', 4, 3) == 12
    assert simple_calculator('divide', 6, 2) == 3

def test_simple_calculator_errors():
    with pytest.raises(ValueError):
        simple_calculator('invalid', 1, 2)
    with pytest.raises(ValueError):
        simple_calculator('divide', 1, 0)

def test_binary_search():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 3) == 2
    assert binary_search(arr, 1) == 0
    assert binary_search(arr, 5) == 4
    assert binary_search(arr, 6) == -1

def test_bank_account():
    account = BankAccount('123', 100)
    assert account.get_balance() == 100
    
    account.deposit(50)
    assert account.get_balance() == 150
    
    account.withdraw(30)
    assert account.get_balance() == 120
    
    with pytest.raises(ValueError):
        account.withdraw(200)
