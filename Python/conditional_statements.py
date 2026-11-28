name = input("Enter name: ")
age = int(input("Enter age: "))

if age < 0:
    print("Invalid age. Age cannot be negative")

elif age >= 18:
    print("You have the right vote")

elif age < 18:
    print("No right to vote")

else:
    print("Invalid entry")