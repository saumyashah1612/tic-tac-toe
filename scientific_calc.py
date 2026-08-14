import math


def calculator():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Sin")
        print("8. Cos")
        print("9. Tan")
        print("10. Log")
        print("11. Natural Log (ln)")
        print("12. Factorial")
        print("13. π")
        print("14. e")
        print("15. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a + b)

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a - b)

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", a * b)

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", a / b)

        elif choice == "5":
            a = float(input("Enter base: "))
            b = float(input("Enter power: "))
            print("Result:", a ** b)

        elif choice == "6":
            a = float(input("Enter number: "))

            if a < 0:
                print("Cannot find square root of a negative number!")
            else:
                print("Result:", math.sqrt(a))

        elif choice == "7":
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.sin(math.radians(angle)))

        elif choice == "8":
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.cos(math.radians(angle)))

        elif choice == "9":
            angle = float(input("Enter angle in degrees: "))
            print("Result:", math.tan(math.radians(angle)))

        elif choice == "10":
            a = float(input("Enter number: "))

            if a <= 0:
                print("Log is only defined for positive numbers!")
            else:
                print("Result:", math.log10(a))

        elif choice == "11":
            a = float(input("Enter number: "))

            if a <= 0:
                print("ln is only defined for positive numbers!")
            else:
                print("Result:", math.log(a))

        elif choice == "12":
            a = int(input("Enter a non-negative integer: "))

            if a < 0:
                print("Factorial is not defined for negative numbers!")
            else:
                print("Result:", math.factorial(a))

        elif choice == "13":
            print("π =", math.pi)

        elif choice == "14":
            print("e =", math.e)

        elif choice == "15":
            print("Calculator closed.")
            break

        else:
            print("Invalid choice! Please choose 1-15.")


calculator()