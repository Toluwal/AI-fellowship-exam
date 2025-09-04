# Question 1

def add(a, b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a, b):
    return a ** b

def divide(a, b):
    return a / b

def modulus(a, b):
    return a % b

print("select operations")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus ")
while True:
    try:
        choice = input("1/2/3/4l5")
        num_1 = input("Enter the first number: ")
        num_2 = input("Enter the second number")
        if choice == "1":
            print(num_1 + num_2)
        elif choice == "2":
            print(num_1 - num_2)
        elif choice == "3":
            print(num_1 ** num_2)
        elif choice == "4":
            print(num_1 / num_2)
        elif choice == "5":
            print(num_1 % num_2)
        else:
            print("invalid input")
            break
    except Exception as e:
        print(f" Error: {e}")




# question 2



#while True
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit"__
        print("Goodbye!")
        break       # break out of loop
num = int(input("Enter a number: "))   # convert to integer
print(num)
    
if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


# Question 3

while True:
    age = int(input("Enter your age : "))
    try:
        if age >= 18:
            print("You can vote")
        elif:
            print("You cannot vote")
        else:
            print("Exit")
        break
    except Exception as e:
        print("Invalid input")