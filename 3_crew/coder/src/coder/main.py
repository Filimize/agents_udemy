#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from coder.crew import Coder

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    inputs = {
        "assignment": "Write a Python function that create the normal distribution graph with mean 0 and standard deviation 1."}
    
    results = Coder().crew().kickoff(inputs=inputs)
    print(results.raw)