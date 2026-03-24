
from app.auth.signup import Signup
from app.auth.login import Login
from app.dashboard.admin_dashboard import AdminDashboard
from app.dashboard.staff_dashboard import StaffDashboard
from app.logs.logger import log_error

class AuthMenu:

    """ye authmenu ke name se class hai"""

    def __init__(self):

        self.s = Signup()
        self.l = Login()

    def menu(self):

        """ye menu ke name se  function hai"""

        while True:

            try:

                print("\n=====********** AUTH MENU ************=====")

                print("1 Signup")
                print("2 Login")
                print("3 Exit")

                choice = input("please Enter choice: ")

                if not choice.isdigit():
                    print("Enter digits only")
                    continue

                choice = int(choice)

                if choice == 1:

                    self.s.signup()

                elif choice == 2:

                    role = self.l.login()

                    if role == "admin":
                        AdminDashboard().menu()

                    elif role == "staff":
                        StaffDashboard().menu()

                elif choice == 3:

                    break

                else:

                    print("Invalid choice")

            except Exception as e:

                log_error(e)














































































































