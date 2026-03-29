

# from app.order.order_manage import OrderManage
# from app.auth.signup import Signup
# from app.menu.menu import Menu
# from app.billing.bill import Billing   
# from app.booking.book import Booking   
# from app.logs.logger import log_error


# class AdminDashboard:

#     """Admin dashboard system"""

#     def __init__(self):
#         self.order = OrderManage()
#         self.signup = Signup()
#         self.menu_manage = Menu()
#         self.bill = Billing()
#         self.booking = Booking()   
#     def view_staff(self):

#         """Staff list show karne ke liye"""

#         try:
#             users = self.signup.db.read(self.signup.file)

#             print("\n===== STAFF LIST =====")

#             for u in users:
#                 if u["role"] == "staff":
#                     print(u["name"], "-", u["email"])

#         except Exception as e:
#             log_error(e)

#     def menu(self):

#         """Admin dashboard ka menu"""

#         while True:

#             try:
#                 print("\n===== ADMIN DASHBOARD =====")

#                 print("1 Add Staff")
#                 print("2 View Staff")
#                 print("3 Add Order")
#                 print("4 View Orders")
#                 print("5 Update Order")

#                 print("\n--- MENU MANAGEMENT ---")
#                 print("6 Show Menu")
#                 print("7 Add Menu Item")
#                 print("8 Update Menu Item")
#                 print("9 Delete Menu Item")

#                 print("\n--- BOOKING ---")
#                 print("10 View Booking")   

#                 print("\n--- BILLING ---")
#                 print("11 Generate Bill")

#                 print("12 Back")

#                 choice = input("Enter choice: ")

#                 if not choice.isdigit():
#                     continue

#                 choice = int(choice)

#                 if choice == 1:
#                     self.signup.signup()

#                 elif choice == 2:
#                     self.view_staff()

#                 elif choice == 3:
#                     self.order.add_order()

#                 elif choice == 4:
#                     self.order.view_orders()

#                 elif choice == 5:
#                     self.order.update_order()

#                 elif choice == 6:
#                     self.menu_manage.show()

#                 elif choice == 7:
#                     self.menu_manage.add()

#                 elif choice == 8:
#                     self.menu_manage.update()

#                 elif choice == 9:
#                     self.menu_manage.delete()

#                 elif choice == 10:
#                     self.booking.view_booking()   

#                 elif choice == 11:
#                     self.bill.generate_bill()

#                 elif choice == 12:
#                     break

#                 else:
#                     print("Invalid choice")

#             except Exception as e:
#                 log_error(e)





from app.order.order_manage import OrderManage
from app.auth.signup import Signup
from app.menu.menu import Menu
from app.billing.bill import Billing   
from app.booking.book import Booking   
from app.reports.report import Report  
from app.logs.logger import log_error


class AdminDashboard:

    """Admin dashboard system"""

    def __init__(self):
        self.order = OrderManage()
        self.signup = Signup()
        self.menu_manage = Menu()
        self.bill = Billing()
        self.booking = Booking()
        self.report = Report()  
    def view_staff(self):

        """Staff list show karne ke liye"""

        try:
            users = self.signup.db.read(self.signup.file)

            print("\n===== STAFF LIST =====")

            for u in users:
                if u["role"] == "staff":
                    print(u["name"], "-", u["email"])

        except Exception as e:
            log_error(e)

    def menu(self):

        """Admin dashboard ka menu"""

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

                print("\n--- BOOKING ---")
                print("10 View Booking")   

                print("\n--- BILLING ---")
                print("11 Generate Bill")

                print("\n--- REPORT ---")
                print("12  Report")   

                print("13 Back")  

                choice = input("please Enter  your choice: ")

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
                    self.booking.view_booking()

                elif choice == 11:
                    self.bill.generate_bill()

                elif choice == 12:
                    self.report.generate_report()   

                elif choice == 13:
                    break

                else:
                    print("Invalid choice")

            except Exception as e:
                log_error(e)





























































































































































































































