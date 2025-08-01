age = int(input("Enter your age: "))

if age > 20:
    print("Your too old to enter the class.")
elif age < 20:
    if age < 10:
        print("You are too young to enter the class.")
    else:
        print("You can enter the class.")

