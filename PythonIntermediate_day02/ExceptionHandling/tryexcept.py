try:
    value = int(input("enter a number: "))
    print(10/value)

except ValueError:
    print("Invalid input! please enter a number.")

except ZeroDivisionError:
    print("Cannot divide by zero!")