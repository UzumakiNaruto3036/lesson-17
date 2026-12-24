def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
print("these are the operations you can perform:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("Enter choice(1/2/3/4): ")
try:

 num_1 = float(input("Enter first number: "))
 num_2 = float(input("Enter second number: "))
 if choice == '1':
    print(num_1, "+", num_2, "=", add(num_1, num_2))
 elif choice == '2':
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))
 elif choice == '3':
    print(num_1, "*", num_2, "=", multiply(num_1, num_2))
 elif choice == '4':
    print(num_1, "/", num_2, "=", divide(num_1, num_2))
 else:
    print("wrong choice choose between 1,2,3,4")
except ValueError:
 print("Invalid input: Please enter numeric values for the numbers.")  