def addition(first_number, second_number):
    return first_number + second_number

def subtraction(first_number, second_number):
    return first_number - second_number

def multiplication(first_number, second_number):
    return first_number * second_number

def division(first_number, second_number):
    try:
        return first_number / second_number
    except ZeroDivisionError:
        raise ValueError("Error: Division by zero is not allowed.")

operations = {"+": addition, "-": subtraction, "*": multiplication, "/": division}
def get_valid_number():
    while True:
        try:
            number = float(input("Enter a number: "))
            break
        except ValueError:
            print("Error: Please enter a valid number.")
    return number
def get_valid_operation():
    while True:
        operation = input("Enter the operation (+, -, *, /): ")
        if operation in operations:
            break
        else:
            print("Error: Please enter a valid operation. Please use +, -, *, or /.")
    return operation
def show_menu(menu_options):
    last_option = max(map(int, menu_options.keys()))
    while True: 
        menu_text = ""
        for key, value in menu_options.items(): 
            menu_text += f"{key}. {value['name']}\n"
        menu = input(f"Welcome to the calculator! Please choose an option:\n"
                    f"{menu_text}"
                    f"Choose an option (1-{last_option}): ")
        if menu in menu_options:
            break
        else:
            print(f"Error: Please enter a valid option (1-{last_option}): ")
    return menu

def calculate():
    first_number = get_valid_number()
    operation = get_valid_operation()
    second_number = get_valid_number()

    try:
        result = operations[operation](first_number, second_number)
        calculation = {
        "first_number": first_number,
        "operation": operation,
        "second_number": second_number,
        "result": result
        }
        return calculation
    except ValueError as e:
        print(e)
        return None
def show_result(calculation):
    print(
        f"The result of {calculation['first_number']} "
        f"{calculation['operation']} "
        f"{calculation['second_number']} is : "
        f"{calculation['result']}"
    )
def get_continue_choice():
    while True:
        choice = input("Do you want to perform another calculation? (yes/no):").lower()
        if choice in ["yes", "no"]:
            break
        else:
            print("Error: Please enter 'yes' or 'no'.")
    return choice

def show_history(history_list): 
    if not history_list:
        print("No calculation has been performed yet.")
    else:
        print("Calculation History:")
        for calculation in history_list:
            print(
                f"{calculation['first_number']} "
                f"{calculation['operation']} "
                f"{calculation['second_number']} = "
                f"{calculation['result']}"
            )

def clear_history(history_list):
    history_list.clear()
    print("Calculation history cleared.")

def run_calculator(history_list):
    continue_calculation = "yes"
    while continue_calculation == "yes":
        calculation = calculate()
        if calculation is not None:
            show_result(calculation)
            history_list.append(calculation)
        continue_calculation = get_continue_choice()

def main():
    history_list = []
    menu_options = {"1": {"name": "Calculator", 
                        "action": run_calculator},
                    "2": {"name": "View history", 
                        "action": show_history},
                    "3": {"name": "Clear history", 
                        "action": clear_history},
                    "4": {"name": "Exit", 
                        "action": None} } 
    while True:
        menu_choice = show_menu(menu_options)
        if menu_choice == "4":
            break
        menu_options[menu_choice]["action"](history_list)
    print("Thank you for using the calculator. Goodbye!")
if __name__ == "__main__": # pragma: no cover
    main()