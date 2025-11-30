import datetime

def deposit(users, uname):
    try:
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Amount must be positive.")
            return
        users[uname]['balance'] += amount
        users[uname]['total_deposit'] += amount
        users[uname]['latest_deposit'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        print(f"Deposited ₱{amount:.2f}")
    except:
        print("Invalid input.")


def withdraw(users, uname):
    try:
        amount = float(input("Enter amount to withdraw (minimum ₱200): "))

        if amount < 200:
            print("You can only withdraw ₱200 or more.")
            return

        current_balance = users[uname]['balance']

        if current_balance - amount < 200:
            print("You must leave at least ₱200 in your account after withdrawal.")
            return

        users[uname]['balance'] -= amount
        users[uname]['total_withdraw'] += amount
        users[uname]['latest_withdraw'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        print(f"Withdrew ₱{amount:.2f}")

    except:
        print("Invalid input.")


def check_balance(users, uname):
    u = users[uname]
    print(f"\n--- Account Summary ---")
    print(f"User ID: {u['user_id']}")
    print(f"Username: {uname}")
    print(f"Balance: ₱{u['balance']:.2f}")
    print(f"Total Deposited: ₱{u['total_deposit']:.2f}")
    print(f"Total Withdrawn: ₱{u['total_withdraw']:.2f}")
    print(f"Latest Deposit: {u['latest_deposit']}")
    print(f"Latest Withdraw: {u['latest_withdraw']}")


