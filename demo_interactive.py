#!/usr/bin/env python3
"""
Demo script for the Todo Console Application Interactive Mode
This script shows how to use the new interactive menu feature.
"""

def demo():
    print("=== Todo Console Application Interactive Mode Demo ===\n")

    print("The Todo Console Application now includes an interactive mode!")
    print("This mode provides a menu-driven interface that runs in an infinite loop")
    print("until the user chooses to exit.\n")

    print("To use the interactive mode, run one of these commands:\n")

    print("  python -m src.cli.main --interactive")
    print("  python -m src.cli.main -i")
    print("  todo --interactive    (if installed)\n")

    print("Once in interactive mode, you'll see a menu like this:\n")

    print("="*50)
    print("TODO CONSOLE APPLICATION - INTERACTIVE MODE")
    print("="*50)
    print("1. Add Task")
    print("2. List All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("="*50)

    print("\nThe program will continuously accept user input until option 7 (Exit) is selected.")
    print("Each menu option provides a guided interface for performing todo operations.")
    print("All existing command-line functionality remains available as before.\n")

    print("=== Demo completed ===")


if __name__ == "__main__":
    demo()