import os
from fileHandler import read_users, write_users

ADMIN_FILE = "adminData.txt"

def load_admins():
    admins = {}
    if not os.path.exists(ADMIN_FILE):
        with open(ADMIN_FILE, "w") as f:
            f.write("ADMIN NAME       PASSWORD     TOTAL SEARCHES\n")
    else:
        with open(ADMIN_FILE, "r") as f:
            lines = f.readlines()[2:]
            for line in lines:
                parts = line.strip().split()
                if len(parts) == 3:
                    name, pwd, searches = parts
                    admins[name] = {"password": pwd, "searches": int(searches)}

    if "admin" not in admins:
        admins["admin"] = {"password": "admin1", "searches": 0}
        save_admins(admins)

    return admins

def save_admins(admins):
    with open(ADMIN_FILE, "w") as f:
        name_width = 15
        pwd_width = 12
        search_width = 14
        f.write(f"{'ADMIN NAME':<{name_width}} {'PASSWORD':<{pwd_width}} {'TOTAL SEARCHES':<{search_width}}\n")
        f.write("-" * (name_width + pwd_width + search_width) + "\n")
        for name, data in admins.items():
            f.write(f"{name:<{name_width}} {data['password']:<{pwd_width}} {data['searches']:<{search_width}}\n")

def admin_login(admins):
    print("\n--- Admin Login ---")
    name = input("ADMIN NAME: ")
    pwd = input("ADMIN PASSWORD: ")

    if name in admins and admins[name]["password"] == pwd:
        print(f"Welcome Admin {name}!\n")
        return name
    else:
        print("Invalid admin credentials.\n")
        return None

def search_user_by_id(users):
    uid = input("Enter USER ID to search (e.g., MBU-001): ").strip()
    found = False
    for uname, data in users.items():
        if uname == "_last_id":
            continue
        if data["user_id"] == uid:
            print(f"\n--- User Found ---")
            print(f"Username: {uname}")
            print(f"Balance: ₱{data['balance']:.2f}")
            print(f"Total Deposit: ₱{data['total_deposit']:.2f}")
            print(f"Total Withdraw: ₱{data['total_withdraw']:.2f}")
            print(f"Latest Deposit: {data['latest_deposit']}")
            print(f"Latest Withdraw: {data['latest_withdraw']}\n")
            found = True
            break
    if not found:
        print("User not found.\n")

def delete_user_by_id(users):
    uid = input("Enter USER ID to delete (e.g., MBU-001): ").strip()
    found_username = None

    for uname, data in users.items():
        if uname == "_last_id":
            continue
        if data["user_id"] == uid:
            found_username = uname
            break

    if found_username:
        confirm = input(f"Are you sure you want to delete user '{found_username}' (ID: {uid})? (yes/no): ").strip().lower()
        if confirm == "yes":
            del users[found_username]
            write_users(users)
            print(f"User '{found_username}' deleted successfully.\n")
        else:
            print("Deletion cancelled.\n")
    else:
        print("User not found.\n")

def admin_dashboard(admin_name, admins, users):
    while True:
        print("--- Admin Dashboard ---")
        print("1. Search user by ID")
        print("2. Delete user by ID")
        print("3. Logout")
        choice = input("Choose: ")

        if choice == "1":
            search_user_by_id(users)
            admins[admin_name]["searches"] += 1
            save_admins(admins)
        elif choice == "2":
            delete_user_by_id(users)
        elif choice == "3":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice.\n")





admins = load_admins()
users = read_users()

admin_name = admin_login(admins)
if admin_name:
    admin_dashboard(admin_name, admins, users)