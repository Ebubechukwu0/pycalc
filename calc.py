print("Welcome to the Calculator Program!")
print("This program will perform basic arithmetic operations.")

x= input("Enter a number: ")
y = input("Enter another number: ")


print("You can perform the following operations:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication") 
print("4. Division")

choice = input("Enter the number corresponding to the operation you want to perform: ")

if choice == '1':
    result = float(x) + float(y)
    print(f"The result of adding {x} and {y} is: {result}")

elif choice == '2':
    result = float(x) - float(y)
    print(f"The result of subtracting {y} from {x} is: {result}")

elif choice == '3':
    result = float(x) * float(y)
    print(f"The result of multiplying {x} and {y} is: {result}")

elif choice == '4':
    if float(y) != 0:
        result = float(x) / float(y)
        print(f"The result of dividing {x} by {y} is: {result}")

    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid choice. Please select a valid operation.")       