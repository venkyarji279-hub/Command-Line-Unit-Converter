# Command-Line Unit Converter

A beginner-friendly Python command-line project that converts length, weight, and temperature units.

## Features

- Length: kilometers to miles and miles to kilometers
- Weight: kilograms to pounds and pounds to kilograms
- Temperature: Celsius to Fahrenheit and Fahrenheit to Celsius
- Menu-driven interface
- Separate functions for each conversion
- Input validation for invalid numbers and menu choices
- Results displayed to two decimal places

## Requirements

- Python 3.8 or newer
- No external packages are required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python unit_converter.py
   ```

   On some systems, use `python3 unit_converter.py`.

## Sample run

```text
========== COMMAND-LINE UNIT CONVERTER ==========
1. Length Conversion
2. Weight Conversion
3. Temperature Conversion
4. Exit
Enter your choice (1-4): 1

--- LENGTH CONVERTER ---
1. Kilometers to Miles
2. Miles to Kilometers
0. Back to main menu
Choose an option: 1
Enter kilometers: 10
Result: 6.21 miles
```

## Project structure

```text
command_line_unit_converter/
├── unit_converter.py
└── README.md
```

## Concepts practised

- Python functions
- User input and output
- Conditional statements
- `while` loops
- Exception handling with `try` / `except`
- Numeric calculations and formatted output
