# Quick-Calc

## Project Description
Quick-Calc is a lightweight, reliable calculator application built in Python. It features an interactive Command Line Interface (CLI) that allows users to perform basic arithmetic operations (addition, subtraction, multiplication, division), reset the current calculation (Clear), and safely handles edge cases like division by zero.

## Setup Instructions
1. Ensure you have Python 3.x installed on your system.
2. Clone this repository to your local machine.
3. Install the testing dependencies by running:
   `python -m pip install pytest`

## How to Run the Application
To start the interactive calculator in your terminal, simply run:
`python calculator.py`
Follow the on-screen instructions to input numbers and operators. Type `q` to quit at any time.

## How to Run Tests
To execute the automated test suite (unit and integration tests), run the following command in the root directory:
`python -m pytest test_calculator.py -v`

## Testing Framework Research: Pytest vs Unittest
For this project, I evaluated **Unittest** (Python's built-in framework) and **Pytest**. 

Unittest is robust and requires no external installations, but its syntax is verbose, heavily relying on classes and camelCase assertions (like `assertEqual`), which feels less native to Python's typical style. 

Pytest, on the other hand, requires a simple `pip install` but offers a significantly cleaner syntax. It allows tests to be written as simple functions and uses standard Python `assert` statements. Pytest also provides better output formatting for failed tests. I chose **Pytest** for this project because its concise nature leads to more readable code and faster test development.