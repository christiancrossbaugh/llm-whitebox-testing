"""
Sample functions of varying complexity for LLM test generation experiments.
Each function represents different programming constructs as specified in the methodology.
"""

def simple_calculator(operation: str, a: float, b: float) -> float:
    """
    A simple calculator function with basic error handling and branching.
    
    Args:
        operation: One of 'add', 'subtract', 'multiply', 'divide'
        a: First number
        b: Second number
    
    Returns:
        Result of the operation
    
    Raises:
        ValueError: If operation is invalid or division by zero
    """
    operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 0
    }
    
    if operation == 'divide' and b == 0:
        raise ValueError("Division by zero")
    
    if operation not in operations:
        raise ValueError(f"Invalid operation: {operation}")
    
    return operations[operation](a, b)


def binary_search(arr: list, target: int) -> int:
    """
    Recursive binary search implementation.
    
    Args:
        arr: Sorted list of integers
        target: Number to find
    
    Returns:
        Index of target if found, -1 otherwise
    """
    def _binary_search(arr: list, target: int, left: int, right: int) -> int:
        if left > right:
            return -1
        
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            return _binary_search(arr, target, left, mid - 1)
        else:
            return _binary_search(arr, target, mid + 1, right)
    
    return _binary_search(arr, target, 0, len(arr) - 1)


class BankAccount:
    """
    A class representing a bank account with various operations and state management.
    """
    def __init__(self, account_id: str, initial_balance: float = 0):
        self.account_id = account_id
        self._balance = initial_balance
        self._transactions = []
        self._is_frozen = False
    
    def deposit(self, amount: float) -> float:
        """Deposit money into account"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        if self._is_frozen:
            raise ValueError("Account is frozen")
        
        self._balance += amount
        self._transactions.append(('deposit', amount))
        return self._balance
    
    def withdraw(self, amount: float) -> float:
        """Withdraw money from account"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self._is_frozen:
            raise ValueError("Account is frozen")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        
        self._balance -= amount
        self._transactions.append(('withdraw', amount))
        return self._balance
    
    def get_balance(self) -> float:
        """Get current balance"""
        return self._balance
    
    def freeze_account(self):
        """Freeze the account"""
        self._is_frozen = True
    
    def unfreeze_account(self):
        """Unfreeze the account"""
        self._is_frozen = False
    
    def get_transaction_history(self) -> list:
        """Get list of all transactions"""
        return self._transactions.copy()


def process_text_file(file_path: str, operations: list) -> dict:
    """
    Process a text file with multiple operations and error handling.
    
    Args:
        file_path: Path to text file
        operations: List of operations to perform ('count_lines', 'count_words', 'find_pattern')
    
    Returns:
        Dictionary with results of each operation
    """
    results = {}
    
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            lines = content.split('\n')
            
            for op in operations:
                if op == 'count_lines':
                    results['line_count'] = len(lines)
                elif op == 'count_words':
                    words = content.split()
                    results['word_count'] = len(words)
                elif op == 'find_pattern':
                    # Count lines containing alphanumeric characters
                    pattern_count = sum(1 for line in lines if any(c.isalnum() for c in line))
                    results['pattern_count'] = pattern_count
                else:
                    results[f'invalid_operation_{op}'] = None
                    
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")
    except Exception as e:
        raise RuntimeError(f"Error processing file: {str(e)}")
    
    return results