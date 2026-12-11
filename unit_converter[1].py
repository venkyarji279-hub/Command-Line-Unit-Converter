"""
Command-Line Unit Converter
Converts length, weight, and temperature units using functions.
"""

def km_to_miles(kilometers):
    return kilometers * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kilograms):
    return kilograms * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def get_number(prompt):
    """Read a number and reject invalid or non-finite input."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if value != value or value in (float("inf"), float("-inf")):
                print("Please enter a valid finite number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def choose_conversion(title, options):
    print(f"\n--- {title} ---")
    for number, description in options.items():
        print(f"{number}. {description}")
    print("0. Back to main menu")
    return input("Choose an option: ").strip()


def run_length_converter():
    choice = choose_conversion("LENGTH CONVERTER", {
        "1": "Kilometers to Miles",
        "2": "Miles to Kilometers"
    })
    if choice == "0":
        return
    if choice == "1":
        value = get_number("Enter kilometers: ")
        print(f"Result: {km_to_miles(value):.2f} miles")
    elif choice == "2":
        value = get_number("Enter miles: ")
        print(f"Result: {miles_to_km(value):.2f} kilometers")
    else:
        print("Invalid menu option.")


def run_weight_converter():
    choice = choose_conversion("WEIGHT CONVERTER", {
        "1": "Kilograms to Pounds",
        "2": "Pounds to Kilograms"
    })
    if choice == "0":
        return
    if choice == "1":
        value = get_number("Enter kilograms: ")
        print(f"Result: {kg_to_pounds(value):.2f} pounds")
    elif choice == "2":
        value = get_number("Enter pounds: ")
        print(f"Result: {pounds_to_kg(value):.2f} kilograms")
    else:
        print("Invalid menu option.")


def run_temperature_converter():
    choice = choose_conversion("TEMPERATURE CONVERTER", {
        "1": "Celsius to Fahrenheit",
        "2": "Fahrenheit to Celsius"
    })
    if choice == "0":
        return
    if choice == "1":
        value = get_number("Enter temperature in Celsius: ")
        print(f"Result: {celsius_to_fahrenheit(value):.2f} °F")
    elif choice == "2":
        value = get_number("Enter temperature in Fahrenheit: ")
        print(f"Result: {fahrenheit_to_celsius(value):.2f} °C")
    else:
        print("Invalid menu option.")


def main():
    while True:
        print("\n========== COMMAND-LINE UNIT CONVERTER ==========")
        print("1. Length Conversion")
        print("2. Weight Conversion")
        print("3. Temperature Conversion")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            run_length_converter()
        elif choice == "2":
            run_weight_converter()
        elif choice == "3":
            run_temperature_converter()
        elif choice == "4":
            print("Thank you for using the Unit Converter. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
