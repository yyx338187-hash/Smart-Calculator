#Calculator?#
#By MEEEeee#
#Require Python 3.14.7 final#
#Cuz I forgets#
#cd "C:\Users\User\Desktop\Python code\smart-calculator"#
#git status#
#git add .#
#git status#
#git commit -m "Add credits function"#
#git push#
#Yup#

import pyfiglet
import time
import operations as cal
import tests

tests.run_tests()

figlet = pyfiglet.Figlet(font="standard")
print(figlet.renderText("Smart Calculator"))


def end_program():
    while True:
        result = input("\nDo you want to continue? (yes/no) ").lower()
        
        if result not in valids:
            print("\nInvalid input. Please enter 'yes' or 'no'.")
            time.sleep(0.25)
            continue
            
        if result == "no" or result == "end":
            print("\nGood bye!")
            exit()
        elif result == "yes":
            time.sleep(0.25)
            return True
def greet_user(name, greeting="Welcome"):
    print(greeting + ", " + name + "!")
def operation_menu(title="Available operations"):
    symbols = [
        "(+)",
        "(-)",
        "(*)",
        "(/)",
    ]
    available_operations = [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
    ]
    print(f"\n{title}:")
    for number, (symbol, available_operation) in enumerate(zip(symbols, available_operations), start=1):
        print(f"{number}. {available_operation}{symbol}")
operation_functions = {
    "+": cal.addition,
    "addition": cal.addition,
    "1": cal.addition,

    "-": cal.subtraction,
    "subtraction": cal.subtraction,
    "2": cal.subtraction,

    "*": cal.multiplication,
    "multiplication": cal.multiplication,
    "3": cal.multiplication,

    "/": cal.division,
    "division": cal.division,
    "4": cal.division,
}
valids = {
    "yes",
    "no",
    "end",
    }

time.sleep(1.25)
name = input("\nWelcome to Smart Calculator!\n\nWhat is your name? ")
greet_user(name)

tests.run_tests()

while True:
    try:
        number1 = input("\nEnter your first number: ").lower()
        if number1 == "end":
            exit()
        number1 = float(number1)
        
        operation_menu()
        operation = input("\nChoose calculation: ").lower()
        if operation == "end":
            exit()
        if operation not in operation_functions:
            print("\nInvalid operation.")
            continue
            
        number2 = input("\nEnter your second number: ").lower()
        if number2 == "end":
            exit()
        number2 = float(number2)
        
        selected_function = operation_functions[operation]
        a, b = selected_function(number1, number2)
        
        if a:
            print("\nThe result is: " + str(b))
        else:
            print("\nError: " + str(b))
            
        time.sleep(0.75)
        
        end_program()
        
    except ValueError:
        print("\nInvalid input. Please enter a valid number.")
        continue