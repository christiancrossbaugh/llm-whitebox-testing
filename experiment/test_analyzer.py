"""
Enhanced metrics collection for test analysis.
"""
import ast
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class TestMetrics:
    test_count: int = 0
    assertion_count: int = 0
    error_checks: int = 0
    edge_cases: int = 0
    unique_inputs: set = None
    
    def __post_init__(self):
        if self.unique_inputs is None:
            self.unique_inputs = set()

class TestAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.metrics = TestMetrics()
        self.current_test = None
    
    def visit_FunctionDef(self, node):
        if node.name.startswith('test_'):
            self.metrics.test_count += 1
            self.current_test = node.name
            # Look for edge case indicators in docstring or name
            if (hasattr(node, 'docstring') and 
                any(term in node.docstring.lower() 
                    for term in ['edge', 'boundary', 'limit', 'error'])):
                self.metrics.edge_cases += 1
        self.generic_visit(node)
    
    def visit_Call(self, node):
        if isinstance(node.func, ast.Attribute):
            if node.func.attr == 'raises':
                self.metrics.error_checks += 1
        self.generic_visit(node)
    
    def visit_Assert(self, node):
        self.metrics.assertion_count += 1
        # Extract test inputs for uniqueness analysis
        if isinstance(node.test, ast.Compare):
            if isinstance(node.test.left, ast.Call):
                args = [self._get_arg_value(arg) for arg in node.test.left.args]
                self.metrics.unique_inputs.add(tuple(args))
        self.generic_visit(node)
    
    def _get_arg_value(self, node):
        if isinstance(node, ast.Num):
            return node.n
        elif isinstance(node, ast.Str):
            return node.s
        elif isinstance(node, ast.List):
            return [self._get_arg_value(elt) for elt in node.elts]
        return str(type(node).__name__)

def analyze_test_file(file_path: str) -> Dict[str, Any]:
    """Analyze a test file for various metrics."""
    with open(file_path, 'r') as f:
        tree = ast.parse(f.read())
    
    analyzer = TestAnalyzer()
    analyzer.visit(tree)
    
    return {
        'test_count': analyzer.metrics.test_count,
        'assertion_count': analyzer.metrics.assertion_count,
        'error_checks': analyzer.metrics.error_checks,
        'edge_cases': analyzer.metrics.edge_cases,
        'input_diversity': len(analyzer.metrics.unique_inputs),
    }