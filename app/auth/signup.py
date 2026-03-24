

from app.database.db import Data
from app.logs.logger import log_error
import uuid
import sys
import msvcrt


def input_password(prompt="Enter Password: "):
    print(prompt, end="", flush=True)
    
    password = ""
    
    while True:
        ch = msvcrt.getch().decode("utf-8")
        
        if ch == "\r":
            print()
            break
        
        elif ch == "\b":
            if len(password) > 0:
                password = password[:-1]
                sys.stdout.write("\b \b")
        
        else:
            password += ch
            sys.stdout.write("*")
    
    return password


class Signup:

    """ye signup ke name se class hai"""

    def __init__(self):
        self.db = Data()
        self.file = "app/database/users.json"

    def signup(self):

        """ye signup ke name se function hai"""

        try:

            print("\n=====********** SIGNUP *********=====")

            name = input("Please Enter Your Name: ").title()

            if not name.replace(" ", "").isalpha():
                print("Only letters allowed")
                return

            email = input("Please Enter your Email: ")

            if "@" not in email:
                print("Invalid email")
                return

            password = input_password("Please Enter Your Password: ").strip()

            if not password.isalnum():
                print("Password alphanumeric")
                return

            users = self.db.read(self.file)

            for u in users:
                if u["email"] == email:
                    print("Email already Exists")
                    return

            user = {
                "id": str(uuid.uuid4()),
                "name": name,
                "email": email,
                "password": password,
                "role": "staff"
            }

            users.append(user)

            self.db.write(self.file, users)

            print("Signup Successful")

        except Exception as e:
            log_error(e)

































































































































































































































































































































