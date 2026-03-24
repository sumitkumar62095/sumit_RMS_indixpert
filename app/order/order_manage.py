
from app.database.db import Data
from app.logs.logger import log_error
import uuid

class OrderManage:

    """ye ordermanage ke name se class hai"""

    def __init__(self):

        self.db = Data()
        self.file = "app/database/orders.json"

    def menu(self):

        """ye menu ke name se function hai"""

        while True:

            try:

                print("\n=====****************** ORDER MENU ******************=====")


                print("1 Add Order")
                print("2 View Orders")
                print("3 Update Order")
                print("4 Back")

                choice = input("please Enter your choice: ")

                if not choice.isdigit():
                    continue

                choice = int(choice)

                if choice == 1:
                    self.add_order()

                elif choice == 2:
                    self.view_orders()

                elif choice == 3:
                    self.update_order()

                elif choice == 4:
                    break

            except Exception as e:

                log_error(e)

    def add_order(self):

        """ye add_order ke name se function hai"""

        try:

            orders = self.db.read(self.file)

            order = {
                "id": str(uuid.uuid4()),
                "item": input("Enter Item: "),
                "qty": int(input("Enter Quantity: ")),
                "price": int(input("Enter Price: "))
            }

            orders.append(order)

            self.db.write(self.file, orders)

            print("Order Added")

        except Exception as e:

            log_error(e)

    def view_orders(self):

        """ye view_order ke name se function hai"""

        try:

            orders = self.db.read(self.file)

            for o in orders:

                print(o)

        except Exception as e:

            log_error(e)

    def update_order(self):

        """ye update_order ke name se function hai"""

        try:

            orders = self.db.read(self.file)

            oid = input("Enter order id: ")

            for o in orders:

                if o["id"] == oid:

                    o["item"] = input("Enter New item: ")
                    o["qty"] = int(input("Enter New Quantity: "))
                    o["price"] = int(input("Enter New price: "))

                    self.db.write(self.file, orders)

                    print("Order updated")

                    return

            print("Order not found")

        except Exception as e:

            log_error(e)





















































































