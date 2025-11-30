import cv2
import os


def signup(users, write_users):
    uname = input("Enter new username (letters and numbers only): ")
    if not uname.isalnum():
        print("Invalid username. Use letters and numbers only.")
        return
    if uname in users:
        print("Username already exists.")
        return

    pwd = input("Enter 6-digit numeric password: ").strip()
    if not (pwd.isdigit() and len(pwd) == 6):
        print("Invalid password. Must be exactly 6 digits.")
        return
    print("Opening camera to capture your photo...")
    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        print("Failed to access the camera.")
        return

    cv2.namedWindow("Press SPACE to capture", cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab frame.")
            break
        cv2.imshow("Press SPACE to capture", frame)

        key = cv2.waitKey(1)
        if key % 256 == 32:  # Space key
            img_path = f"user_photos/{uname}.jpg"
            os.makedirs("user_photos", exist_ok=True)
            cv2.imwrite(img_path, frame)
            print(f"Photo saved as {img_path}")
            break

    cam.release()
    cv2.destroyAllWindows()

    next_id = users.get("_last_id", 0) + 1
    user_id = f"MBU-{next_id:03d}"

    users[uname] = {
        "user_id": user_id,
        "password": pwd,
        "balance": 0.0,
        "total_deposit": 0.0,
        "total_withdraw": 0.0,
        "latest_deposit": "N/A",
        "latest_withdraw": "N/A"
    }
    users["_last_id"] = next_id

    write_users(users)
    print(f"User '{uname}' created successfully. Your ID is {user_id}")




def login(users):
    user_id_input = input("Enter your User ID (e.g., MBU-001): ")
    pwd = input("Enter password: ")

    found_username = None
    for username, data in users.items():
        if username == "_last_id":
            continue
        if data.get("user_id") == user_id_input:
            found_username = username
            break

    if found_username is None:
        print("User ID not found.")
        return None

    if users[found_username]['password'] == pwd:
        print(f"\nCurrent session user: {user_id_input}")
        return found_username
    else:
        print("Invalid password.")
        return None


def delete_account(users, logged_in_username, write_users):

    uname = input("Enter your username to confirm account deletion: ")
    if uname != logged_in_username:
        print("Username does not match the logged-in account. Deletion canceled.")
        return False

    confirm = input("Are you sure you want to delete your account? (yes/no): ").lower()
    if confirm == "yes":
        del users[uname]
        write_users(users)
        print("Account deleted successfully.")
        return True
    else:
        print("Account deletion canceled.")
        return False
