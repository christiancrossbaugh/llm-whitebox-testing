"""
Configuration for the experiment environment.
"""

import os
from datetime import datetime

# Base directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.join(BASE_DIR, 'source_code')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')

# LLM configurations
LLMS = ['gpt4', 'claude', 'codellama']

def get_experiment_dir():
    """Create and return a timestamped directory for the current experiment run"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    exp_dir = os.path.join(RESULTS_DIR, f'experiment_{timestamp}')
    os.makedirs(exp_dir, exist_ok=True)
    return exp_dir

def setup_experiment_dirs(exp_dir):
    """Create directory structure for an experiment run"""
    # Create directories for each LLM
    for llm in LLMS:
        llm_dir = os.path.join(exp_dir, llm)
        os.makedirs(llm_dir, exist_ok=True)
        
        # Create subdirectories for different result types
        os.makedirs(os.path.join(llm_dir, 'tests'), exist_ok=True)
        os.makedirs(os.path.join(llm_dir, 'coverage'), exist_ok=True)
        os.makedirs(os.path.join(llm_dir, 'analysis'), exist_ok=True)
    
    return exp_dir