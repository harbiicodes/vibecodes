users = {"admin": "1234", "juan": "pass123", "maria": "abc123"}  # sample accounts

def validate_passwd(uid, passwd):
    attempts = 1
    while True:
        if users[uid] == passwd:
            print(f"WELCOME {uid}")
            return
        print("Invalid Password")
        if attempts == 3:
            print("Three invalid attempts. Program terminated.")
            exit()
        attempts = attempts + 1
        passwd = input("Enter password again: ")

def verify_id(uid, passwd):
    if uid in users:
        validate_passwd(uid, passwd)
    else:
        print("User id does not exist. Program terminated.")
        exit()


if __name__ == "__main__":
    uid = input("Enter user id: ")
    passwd = input("Enter password: ")
    verify_id(uid, passwd)