# LLM Prerequisite

Python basics study notes, building the foundation for LLM development.

## Project Structure

```
src/
├── basics/          # Basics
│   ├── 01_shortkeys.py           # Shortcuts
│   ├── 02_variables.py           # Variables
│   ├── 03_inputs.py              # Input
│   ├── 04_formatoutput.py        # Formatted Output
│   ├── 05_operators.py           # Operators
│   ├── 06_ifstatement.py         # If Statement
│   ├── 07_whilestatement.py      # While Loop
│   ├── 08_forstatement.py        # For Loop
│   ├── 09_strings.py             # Strings
│   ├── 10_lists.py               # Lists
│   ├── 11_tuples.py              # Tuples
│   ├── 12_sequences.py           # Sequences
│   ├── 13_dict.py                # Dictionaries
│   ├── 14_set.py                 # Sets
│   ├── 15_mutableandimmutable.py # Mutable vs Immutable
│   ├── 16_function.py            # Functions
│   ├── 17_functionparam.py       # Function Parameters
│   ├── 18_functionreturn.py      # Function Return Values
│   ├── 19_variable.py            # Variable Scope
│   ├── 20_function1.py           # Advanced Functions
│   └── 21_recursive.py           # Recursion
│
└── advanced/        # Advanced
    ├── 01_lambda.py                # Lambda Expressions
    ├── 02_highorderfunction.py     # Higher-Order Functions
    ├── 03_highorderfunction2.py    # Higher-Order Functions (Advanced)
    ├── 04_file.py                  # File Operations
    ├── 05_fileos.py               # File & OS Module
    ├── 06_filecopy.py             # File Copy
    ├── 07_class.py                # Classes & Objects
    ├── 08_gctest.py               # Garbage Collection
    ├── 09_class.py                # Classes (Advanced)
    ├── 10_classmethod.py          # Class & Static Methods
    ├── 11_singleinherience.py     # Single Inheritance
    ├── 12_iterartorandgenerator.py # Iterators & Generators
    ├── 13_functionoverride.py     # Method Overriding
    ├── 14_mutilpleinherience.py   # Multiple Inheritance
    ├── 15_private.py              # Encapsulation & Private Attributes
    ├── 16_polymorphsim.py         # Polymorphism
    ├── 17_import.py               # Module Import
    ├── 18_run_module.py           # Module Execution
    ├── 19_importpkg.py            # Package Import
    ├── 20_exception.py            # Exception Handling
    └── 21_exception.py            # Exception Handling (Advanced)
```

## Requirements

- Python >= 3.13
- Package manager: [uv](https://github.com/astral-sh/uv)

## Quick Start

```bash
# Install uv (if not already installed)
brew install uv

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate

# Run an example
python src/basics/01_shortkeys.py
```
