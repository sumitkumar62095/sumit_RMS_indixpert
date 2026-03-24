
from app.order.order_manage import OrderManage
from app.auth.signup import Signup
from app.menu.menu import Menu
from app.billing.bill import Billing   
from app.logs.logger import log_error

class AdminDashboard:

    """ye admindashboard ke name se class hai"""


    def __init__(self):
        self.order = OrderManage()
        self.signup = Signup()
        self.menu_manage = Menu()
        self.bill = Billing()   

    def view_staff(self):

        """ye view_staff ke name se function hai"""

        try:
            users = self.signup.db.read(self.signup.file)

            print("\n===== STAFF LIST =====")

            for u in users:
                if u["role"] == "staff":
                    print(u["name"], "-", u["email"])

        except Exception as e:
            log_error(e)

    def menu(self):

        """ye menu ke name se function hai"""

        while True:

            try:
                print("\n===== ADMIN DASHBOARD =====")

                print("1 Add Staff")
                print("2 View Staff")
                print("3 Add Order")
                print("4 View Orders")
                print("5 Update Order")

                print("\n--- MENU MANAGEMENT ---")
                print("6 Show Menu")
                print("7 Add Menu Item")
                print("8 Update Menu Item")
                print("9 Delete Menu Item")

                print("\n--- BILLING ---")
                print("10 Generate Bill")   

                print("11 Back")

                choice = input("Enter choice: ")

                if not choice.isdigit():
                    continue

                choice = int(choice)

                if choice == 1:
                    self.signup.signup()

                elif choice == 2:
                    self.view_staff()

                elif choice == 3:
                    self.order.add_order()

                elif choice == 4:
                    self.order.view_orders()

                elif choice == 5:
                    self.order.update_order()

                elif choice == 6:
                    self.menu_manage.show()

                elif choice == 7:
                    self.menu_manage.add()

                elif choice == 8:
                    self.menu_manage.update()

                elif choice == 9:
                    self.menu_manage.delete()

                elif choice == 10:  
                    self.bill.generate_bill()

                elif choice == 11:
                    break

                else:
                    print("Invalid choice")

            except Exception as e:
                log_error(e)




































































































































































































































