# by AliGhandali
# github:https://github.com/AliDeveloperCodes

balance = 1500


print("=" * 55)
print("               PYTHON ATM PROJECT")
print("=" * 55)
print("Author : Ali Ghandali")
print("GitHub : https://github.com/AliDeveloperCodes")
print("=" * 55)
print()

print("Welcome to Python Bank!")
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")

choise = int(input("choise an option: "))

if choise == 1:
    print(f"your balance is {balance}$")
    exit_choice = input("For exit send 1: ")
    if exit_choice == "1":
        import os
        os.system("taskkill /F /PID %d" % os.getppid())

elif choise == 2:
    deposit = int(input("Enter how much do you want to deposit: "))
    print(f"New balance: {balance + deposit}$")
    exit_choice = input("For exit send 1: ")
    if exit_choice == "1":
        import os
        os.system("taskkill /F /PID %d" % os.getppid())

elif choise == 3:
    withdraw = int(input("Enter how much do you want to withdraw: "))
    print(f"New balance: {balance - withdraw}$")
    exit_choice = input("For exit send 1: ")
    if exit_choice == "1":
        import os
        os.system("taskkill /F /PID %d" % os.getppid())

elif choise == 4:
    import os
    os.system("taskkill /F /PID %d" % os.getppid())
