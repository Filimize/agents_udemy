from stock_picker.crew import StockPicker
import warnings
warnings.filterwarnings("ignore", category= SyntaxWarning, module = "pysbd")

def run():
    """Run the researcher crew"""
    inputs = {
        'sector': 'technology'
    }

    result = StockPicker().crew().kickoff(inputs = inputs)

    print("\n\n === FINAL RECOMMENDATIONS ===")
    print(result.raw)

if __name__ == "__main__":
    run()