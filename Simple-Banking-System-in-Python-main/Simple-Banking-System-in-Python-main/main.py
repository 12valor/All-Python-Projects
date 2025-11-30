from fileHandler import read_users, write_users
from auth import signup, login, delete_account
from operations import deposit, withdraw, check_balance

users = read_users()

while True:
    print("\n Welcome to MandiaBank")
    print("1. Sign Up")
    print("2. Log In")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        signup(users, write_users)
    elif choice == "2":
        uname = login(users)
        if uname:
            while True:
                print("\n=============================")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. Delete Account")
                print("5. Logout")
                action = input("Choose: ")

                if action == "1":
                    deposit(users, uname)
                    write_users(users)
                elif action == "2":
                    withdraw(users, uname)
                    write_users(users)
                elif action == "3":
                    check_balance(users, uname)
                elif action == "4":
                    if delete_account(users, uname, write_users):
                        break
                elif action == "5":
                    print("Logging out...")
                    break
                else:
                    print("Invalid option.")
    elif choice == "3":
        write_users(users)
        print("Goodbye!")
        break
    else:
        print("Invalid option.")
