"""
Main script to run the LLM test generation experiment.
"""

import os
from runner import ExperimentRunner
from analyzer import ResultsAnalyzer
from config import get_experiment_dir, LLMS

def main():
    # Initialize experiment
    runner = ExperimentRunner()
    
    # Get source files
    source_dir = os.path.join(os.path.dirname(__file__), 'source_code')
    source_files = [
        os.path.join(source_dir, 'sample_functions.py')
    ]
    
    # Run experiments
    print("Starting experiment run...")
    runner.run_experiment(source_files)
    print("Experiment completed.")
    
    # Analyze results
    print("\nAnalyzing results...")
    analyzer = ResultsAnalyzer(runner.exp_dir)
    analyzer.collect_all_metrics(source_files, LLMS)
    analyzer.save_results()
    
    # Print summary
    report = analyzer.generate_report()
    print("\nExperiment Results Summary:")
    print(report)
    
    print(f"\nDetailed results saved in: {runner.exp_dir}")

if __name__ == '__main__':
    main()