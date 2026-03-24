


from app.order.order_manage import OrderManage
from app.menu.menu import Menu
from app.billing.bill import Billing   
from app.logs.logger import log_error

class StaffDashboard:

    """ye staffdashboard ke name se class hai"""

    def __init__(self):
        self.order = OrderManage()
        self.menu_manage = Menu()
        self.bill = Billing()   

    def menu(self):

        """ye menu ke name se function hai"""

        while True:

            try:
                print("\n===== STAFF DASHBOARD =====")

                print("1 Add Order")
                print("2 View Orders")

                print("\n--- MENU ---")
                print("3 Show Menu")

                print("\n--- BILLING ---")
                print("4 Generate Bill")   

                print("5 Back")

                choice = input("Enter choice: ")

                if not choice.isdigit():
                    continue

                choice = int(choice)

                if choice == 1:
                    self.order.add_order()

                elif choice == 2:
                    self.order.view_orders()

                elif choice == 3:
                    self.menu_manage.show()

                elif choice == 4:   
                    self.bill.generate_bill()

                elif choice == 5:
                    break

                else:
                    print("Invalid choice")

            except Exception as e:
                log_error(e)













































































































































































