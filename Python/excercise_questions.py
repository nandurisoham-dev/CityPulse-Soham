# Excercise questions: Loops and functions

# 6.1

print("\nProblem 6.1")
for numbers in range(1, 11):
    print(numbers)

# 6.2

print("\nProblem 6.2")
for numbers in range(2, 21):
    numbers = numbers + 2
    print(numbers, end = " ")
    
# While loop general example

print("While loop example")
a = 0
while a <= 100:
    a += 1
    print(a, end = " ")

# 7.1

# Simple calculator functions

print("\nProblem 7.1")
def add_num(a, b):
    return a + b

def subtract_num(a, b):
    return a - b

def multiply_num(a, b):
    return a * b

def divide_num(a, b):
    return a / b

def main():
    print("Calculator")
    print("Type +, -, /, * or e to quit")
    while True:
        choice = input("Enter choice: ")
        if choice == "+":
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(add_num(a,b))
        
        elif choice == "-":
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(subtract_num(a,b))
            
        elif choice == "*":
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(multiply_num(a,b))
            
        elif choice == "/":
            a = int(input("Enter num 1: "))
            b = int(input("Enter num 2: "))
            print(divide_num(a,b))
            
        elif choice == "e":
            break
            
        else:
            print("Invalid choice")
        
main()