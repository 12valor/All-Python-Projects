import os

database = "bankdata.txt"

header = (
    f"{'USER ID':<10}"
    f"{'USERNAME':<12}"
    f"{'PASSWORD':<12}"
    f"{'BALANCE':<12}"
    f"{'TOTAL DEPOSIT':<16}"
    f"{'TOTAL WITHDRAW':<16}"
    f"{'LATEST DEPOSIT':<20}"
    f"{'LATEST WITHDRAW'}\n"
)


def read_users():
    users = {}
    max_id = 0

    if not os.path.exists(database):
        with open(database, "w") as f:
            f.write(header)
        return users

    with open(database, "r") as f:
        lines = f.readlines()
        for line in lines[1:]:
            line = line.rstrip()
            if not line:
                continue

            try:
                user_id = line[0:10].strip()
                uname = line[10:22].strip()
                pwd = line[22:34].strip()
                bal = float(line[34:46].strip())
                t_dep = float(line[46:62].strip())
                t_wd = float(line[62:78].strip())
                l_dep = line[78:98].strip()
                l_wd = line[98:].strip()

                users[uname] = {
                    "user_id": user_id,
                    "password": pwd,
                    "balance": bal,
                    "total_deposit": t_dep,
                    "total_withdraw": t_wd,
                    "latest_deposit": l_dep,
                    "latest_withdraw": l_wd
                }

                uid_num = int(user_id.split('-')[-1])
                if uid_num > max_id:
                    max_id = uid_num

            except Exception as e:
                print(f"Skipping malformed line:\n{line}\nError: {e}")
                continue
                f.close()

    users["_last_id"] = max_id
    return users

def write_users(users):
    with open(database, "w") as f:
        f.write(header)
        for uname, data in users.items():
            if uname == "_last_id":
                continue

            line = (
                f"{data['user_id']:<10}"
                f"{uname:<12}"
                f"{data['password']:<12}"
                f"{data['balance']:<12.2f}"
                f"{data['total_deposit']:<16.2f}"
                f"{data['total_withdraw']:<16.2f}"
                f"{data['latest_deposit']:<20}"
                f"{data['latest_withdraw']}\n"
            )
            f.write(line)
