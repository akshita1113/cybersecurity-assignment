import datetime

def fake_login():
    username = input("Enter username: ")

    with open("alerts.txt", "a") as file:
        time = datetime.datetime.now()
        file.write(f"Suspicious login attempt: {username} at {time}\n")

    print("Invalid login!")

fake_login()
