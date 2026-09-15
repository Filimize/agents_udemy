#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from financial_researcher.crew import FinancialResearcher

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """Run the Financial Researcher crew"""
    input_data = {
        "company": "Apple Inc."
    }
    results = FinancialResearcher().crew().kickoff(input_data)
    print(results.raw)

if __name__ == "__main__":
    run()