


from app.order.order_manage import OrderManage
from app.menu.menu import Menu
from app.billing.bill import Billing   
from app.booking.book import Booking   
from app.logs.logger import log_error


class StaffDashboard:

    """ye staff dashboard ke name se class hai"""

    def __init__(self):
        self.order = OrderManage()
        self.menu_manage = Menu()
        self.bill = Billing()
        self.booking = Booking()   

    def menu(self):

        """Staff dashboard ka main menu"""

        while True:

            try:
                print("\n===== STAFF DASHBOARD =====")

                print("1 Add Order")
                print("2 View Orders")

                print("\n--- MENU ---")
                print("3 Show Menu")

                print("\n--- BOOKING ---")
                print("4 Add Booking")     
                print("5 View Booking")    

                print("\n--- BILLING ---")
                print("6 Generate Bill")   

                print("7 Back")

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
                    self.booking.add_booking()   

                elif choice == 5:
                    self.booking.view_booking()  

                elif choice == 6:
                    self.bill.generate_bill()

                elif choice == 7:
                    break

                else:
                    print("Invalid choice")

            except Exception as e:
                log_error(e)










































































































































































