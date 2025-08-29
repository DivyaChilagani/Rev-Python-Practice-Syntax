try:
    val = int(input("Enter a number: "))
    print(10 / val)
except ZeroDivisionError:
    print("Divide by zero error!")
except ValueError:
    print("Invalid data as input!")
else:
    print(f"Successfully divided: {val}")
finally:
    print("Project Execution completed")