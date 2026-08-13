"""
Beginner-Friendly Python Calculator
------------------------------------
Demonstrates: variables, functions, loops, and lists.
"""

# ---------- FUNCTIONS ----------
# Each function performs one operation and returns the result.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def show_menu():
    """Displays the calculator options."""
    print("\n----- CALCULATOR MENU -----")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. View History")
    print("6. Exit")
    print("----------------------------")


def get_number(prompt):
    """Keeps asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


# ---------- MAIN PROGRAM ----------

def main():
    # A list to keep track of every calculation performed
    history = []

    # Loop keeps the calculator running until the user chooses to exit
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ")

        if choice == "6":
            print("Goodbye!")
            break

        if choice == "5":
            print("\n----- HISTORY -----")
            if not history:
                print("No calculations yet.")
            else:
                for i, entry in enumerate(history, start=1):
                    print(f"{i}. {entry}")
            continue

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please try again.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        if choice == "1":
            result = add(num1, num2)
            symbol = "+"
        elif choice == "2":
            result = subtract(num1, num2)
            symbol = "-"
        elif choice == "3":
            result = multiply(num1, num2)
            symbol = "*"
        elif choice == "4":
            result = divide(num1, num2)
            symbol = "/"

        # Build a readable record and save it to the history list
        record = f"{num1} {symbol} {num2} = {result}"
        history.append(record)

        print(f"Result: {result}")


# This ensures main() only runs when the script is executed directly
if __name__ == "__main__":
    main()