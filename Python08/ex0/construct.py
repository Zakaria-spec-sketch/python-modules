#!/usr/bin/env python3
import sys
import os
import site
import mazegen.config_parser


def main() -> None:
    # Get the path of the currently executing Python interpreter
    python_executable = sys.executable

    # Check if the current Python environment is a virtual environment
    if sys.base_prefix != sys.prefix:
        # This means we're inside a virtual environment
        venv_name = os.path.basename(sys.prefix)
        # Extract the virtual environment's name
        print("\nMATRIX STATUS: Welcome to the construct")
        print(f"\nCurrent Python: {python_executable}")
        print(f"Virtual Environment: {venv_name}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        print("\nPackage installation path:")

        # Display the site-packages path for the current virtual environment
        for path in site.getsitepackages():
            # Filter and display only the site-packages path inside it
            if path.startswith(sys.prefix):
                print(path)
    else:
        # If not in a virtual environment, display the global environment info
        print("\nMATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {python_executable}")
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\nScripts\nactivate # On Windows")
        print("\nThen run this program again.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
