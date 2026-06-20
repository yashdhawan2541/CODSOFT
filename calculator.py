a = int(input("Enter 1st Number: "))
b = int(input("Enter 2nd Number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice: "))

if choice == 1:
    print("Addition is:", a + b)
elif choice == 2:
    print("Subtraction is:", a - b)
elif choice == 3:
    print("Multiplication is:", a * b)
elif choice == 4:
    if b != 0:
        print("Division is:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Choice")