print("Welcome to the bank")
print("1. View Balance")
print("2. Deposit")
print("3. Withdraw")
option = input("Choose an option: ")
if option == "1":
    students = ["john","zach","Paul","mary","susan"]
    print(students)s
        print(student)
elif option == "2":
    print("Deposit")
elif option == "3":
    print("Withdraw")
else:
    print("Invalid option")
print("Thank you for using the bank")
balance = 1000
amount = int(input("Enter amount: "))
if option == "2":
    balance += amount
    print("New balance is", balance)
elif option == "3":
    if amount > balance:
        print("Insufficient funds")
    else:
        balance -= amount
        print("New balance is", balance)
print("Goodbye!")