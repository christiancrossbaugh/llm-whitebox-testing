"""
Results collection and analysis for LLM white-box test generation experiments.
"""

import os
import json
import pandas as pd
from typing import Dict, List
from coverage import Coverage
import ast

class ResultsAnalyzer:
    def __init__(self, experiment_dir: str):
        self.exp_dir = experiment_dir
        self.metrics = {}

    def analyze_coverage(self, source_file: str, llm: str) -> Dict:
        """
        Analyze coverage metrics for a specific test run.
        """
        cov = Coverage()
        cov_data_file = os.path.join(self.exp_dir, llm, 'coverage', '.coverage')
        
        if os.path.exists(cov_data_file):
            cov.load()
            total_stmts = len(list(cov.get_data().lines(source_file)))
            covered_stmts = len(list(cov.get_data().lines(source_file, True)))
            coverage_pct = (covered_stmts / total_stmts) * 100 if total_stmts > 0 else 0
            
            return {
                'total_statements': total_stmts,
                'covered_statements': covered_stmts,
                'coverage_percentage': coverage_pct
            }
        return {}

    def analyze_test_validity(self, test_file: str) -> Dict:
        """
        Analyze test file for syntax validity and basic metrics.
        """
        try:
            with open(test_file, 'r') as f:
                content = f.read()
                
            # Parse the test file
            tree = ast.parse(content)
            
            # Count number of test functions
            test_functions = len([node for node in ast.walk(tree) 
                               if isinstance(node, ast.FunctionDef) 
                               and node.name.startswith('test_')])
            
            # Count assertions
            assertions = len([node for node in ast.walk(tree)
                           if isinstance(node, ast.Assert)])
            
            return {
                'is_valid': True,
                'test_count': test_functions,
                'assertion_count': assertions
            }
        except SyntaxError:
            return {
                'is_valid': False,
                'test_count': 0,
                'assertion_count': 0
            }

    def collect_all_metrics(self, source_files: List[str], llms: List[str]):
        """
        Collect all metrics for the experiment.
        """
        for source_file in source_files:
            self.metrics[source_file] = {}
            for llm in llms:
                coverage_metrics = self.analyze_coverage(source_file, llm)
                test_file = os.path.join(self.exp_dir, llm, 'tests', 
                                       f'test_{os.path.basename(source_file)}')
                validity_metrics = self.analyze_test_validity(test_file)
                
                self.metrics[source_file][llm] = {
                    'coverage': coverage_metrics,
                    'validity': validity_metrics
                }

    def generate_report(self) -> pd.DataFrame:
        """
        Generate a DataFrame with all metrics for comparison.
        """
        data = []
        for source_file, llm_results in self.metrics.items():
            for llm, metrics in llm_results.items():
                row = {
                    'source_file': source_file,
                    'llm': llm,
                    'coverage_pct': metrics['coverage'].get('coverage_percentage', 0),
                    'test_count': metrics['validity'].get('test_count', 0),
                    'assertion_count': metrics['validity'].get('assertion_count', 0),
                    'is_valid': metrics['validity'].get('is_valid', False)
                }
                data.append(row)
        
        df = pd.DataFrame(data)
        return df

    def save_results(self):
        """
        Save analysis results to files.
        """
        # Save raw metrics
        metrics_file = os.path.join(self.exp_dir, 'analysis_metrics.json')
        with open(metrics_file, 'w') as f:
            json.dump(self.metrics, f, indent=2)
        
        # Save DataFrame report
        report = self.generate_report()
        report_file = os.path.join(self.exp_dir, 'analysis_report.csv')
        report.to_csv(report_file, index=False)