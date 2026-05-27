results = []
operation = 0
sqrt_op1 = 0
sqrt_op2 = 0
success = True
import math

def lines():
    print("---------------------------------")

def help():
    print("Write a available operation and two numbers.\n\nOperations: \n(+)\n(-)\n(*)\n(/)\n(exp)\n(sqrt) \n\nCommands:\nClose:'exit'\nHelp: 'help'")

def welcome():
    print("Welcome to the calculator")
    help()


welcome()
lines()

while True:
    action = input("Please write the action: ")

    if (action == "exit"):
        break
    elif (action == "help"):
        help()
        action = input("Please write the action: ")

    try:
        lines()
        try:
            n1 = int(input("Number 1: "))
            n2 = int(input("Number 2: "))
        except ValueError:
            print("Please enter valid integers.")
            continue

        if (action == "+"):
            operation = round(n1 + n2, 2)
            success = True
        elif (action == "-"):
            operation = round(n1 - n2, 2)
            success = True
        elif (action == "*"):
            operation = round(n1 * n2, 2)
            success = True
        elif (action == "/"):
            operation = round(n1 / n2, 2)
            success = True
        elif (action == "exp"):
            operation = round(math.pow(n1, n2), 2)
            success = True
        elif (action == "sqrt"):
            sqrt_op1 = round(math.sqrt(n1))
            sqrt_op2 = round(math.sqrt(n2))
            success = True
        else:
            success = False
            print("Unvaliable operation!")

        if (success == True):
            lines()
            print("Success!")
            if (action != "sqrt"):
                print(f"result: {operation}")
                results.append(operation)
                
            else:
                print(f"Result sqrt number 1: {sqrt_op1}")
                results.append(sqrt_op1)
                print(f"Result sqrt number 2: {sqrt_op2}")
                results.append(sqrt_op2)
            success = True


    except ZeroDivisionError:
        lines()
        print("You can't divide by zero!")
        lines()
    except ValueError:
        lines()
        print("Invalid value!")
        lines()
    except OverflowError:
        print("The number doesn't calculate because it's so big!")
    finally:
        print(f"Number of resutls: {len(results)}")
        print(f"Results list: {results}")
        lines()