#!/usr/bin/env python3

# Standard library imports
import sys                 # Used to exit the program safely
import importlib           # Used to dynamically import modules
from typing import Any, Tuple, List, Optional

# List of required and optional dependencies
REQUIRED_LIBS: List[str] = ["pandas",  # Data manipulation and analysis
                            "numpy",  # Numerical computations (arrays, math)
                            "matplotlib"  # Data visualization (plots, charts)
                            ]
OPTIONAL_LIBS: List[str] = ["requests"]
# HTTP requests (API calls, web data fetching)


def check_dependency(lib: Any) -> Tuple[bool, Optional[str]]:
    """
    Try to import a library dynamically.

    Returns:
        (True, version) if the library is installed
        (False, None) if the library is missing
    """
    try:
        module = importlib.import_module(lib)  # Dynamically import module
        version: str = getattr(module, "__version__", "unknown")
        return True, version
    except ImportError:
        # If import fails, the dependency is not installed
        return False, None


def check_dependencies() -> bool:
    """
    Check all required and optional dependencies.

    - Prints status for each library
    - Exits program if required dependencies are missing
    """
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:\n")

    missing: List[str] = []  # Store missing required libraries

    # Check required libraries
    for lib in REQUIRED_LIBS:
        ok, version = check_dependency(lib)
        if ok:
            print(f"[OK] {lib} ({version}) - Ready")
        else:
            print(f"[MISSING] {lib} - Not installed")
            missing.append(lib)

    # Check optional libraries (do not stop execution if missing)
    for lib in OPTIONAL_LIBS:
        ok, version = check_dependency(lib)
        if ok:
            print(f"[OK] {lib} ({version}) - Optional feature ready")
        else:
            print(f"[OPTIONAL] {lib} - Not installed")

    # If any required libraries are missing → stop execution
    if missing:
        print("\nMissing required dependencies!")
        print("Install using pip:")
        print("  pip install -r requirements.txt")
        print("\nOr using Poetry:")
        print("  poetry install")

        # Exit program with error code
        sys.exit(1)

    return True


def analyze_matrix_data() -> None:
    """
    Simulate and analyze 'Matrix data' using:
    - pandas for data manipulation
    - numpy for numerical computation
    - matplotlib for visualization
    """

    # Import libraries locally (only after dependency check passes)
    import pandas as pd
    import numpy
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")

    # Number of data points
    n: int = 1000
    print(f"Processing {n} data points...")

    # Generate simulated time series data
    time = numpy.arange(n)

    # Generate a sine wave signal (simulating "Matrix signal")
    signal = numpy.sin(time / 20)

    # Create a pandas DataFrame to structure the data
    df: pd.DataFrame = pd.DataFrame({
        "time": time,
        "matrix_signal": signal
    })

    print("Generating visualization...")

    # Create a plot
    plt.figure(figsize=(10, 5))
    plt.plot(df["time"], df["matrix_signal"], alpha=0.8, label="Raw Signal")

    # Add titles and labels for clarity
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Time")
    plt.ylabel("Signal Strength")
    plt.legend()

    # Save the figure to a file
    plt.savefig("matrix_analysis.png")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    """
    Main entry point of the program.

    - Checks dependencies first
    - Runs analysis only if all required libraries are available
    """
    try:
        if check_dependencies():
            analyze_matrix_data()
    except Exception as e:
        print("error:", e)


if __name__ == "__main__":
    main()
