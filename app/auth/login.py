
from app.database.db import Data
from app.logs.logger import log_error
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


class Login:

    
    def __init__(self):
        self.db = Data()
        self.file = "app/database/users.json"

    def login(self):

       
        try:

            print("\n=====____***** LOGIN ____******=====")

            email = input("Please Enter Your Email : ")
            if "@" not in email:
                print("Invalid email")
                return
            
            password = input_password("Please Enter Your Password: ").strip()

            if not password.isalnum():
                print("Password alphanumeric")
                return

        
            users = self.db.read(self.file)

            for u in users:
                if u["email"] == email and u["password"] == password:
                    print("Login Successful")
                    return u["role"]

            print("Invalid login")
            return None

        except Exception as e:
            log_error(e)
            return None



























































































































































































































































































































