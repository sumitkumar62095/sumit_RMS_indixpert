
# from app.database.db import Data
# from app.logs.logger import log_error
# import uuid

# class OrderManage:

#     """ye ordermanage ke name se class hai"""

#     def __init__(self):

#         self.db = Data()
#         self.file = "app/database/orders.json"

#     def menu(self):

#         """ye menu ke name se function hai"""

#         while True:

#             try:

#                 print("\n=====************* ORDER MENU ************=====")


#                 print("1 Add Order")
#                 print("2 View Orders")
#                 print("3 Update Order")
#                 print("4 Back")

#                 choice = input("please Enter your choice: ")

#                 if not choice.isdigit():
#                     continue

#                 choice = int(choice)

#                 if choice == 1:
#                     self.add_order()

#                 elif choice == 2:
#                     self.view_orders()

#                 elif choice == 3:
#                     self.update_order()

#                 elif choice == 4:
#                     break

#             except Exception as e:

#                 log_error(e)

#     def add_order(self):

#         """ye add_order ke name se function hai"""

#         try:

#             orders = self.db.read(self.file)

#             order = {
#                 "id": str(uuid.uuid4()),
#                 "item": input("Enter Item: "),
#                 "qty": int(input("Enter Quantity: ")),
#                 "price": int(input("Enter Price: "))
#             }

#             orders.append(order)

#             self.db.write(self.file, orders)

#             print("Order Added")

#         except Exception as e:

#             log_error(e)

#     def view_orders(self):

#         """ye view_order ke name se function hai"""

#         try:

#             orders = self.db.read(self.file)

#             for o in orders:

#                 print(o)

#         except Exception as e:

#             log_error(e)

#     def update_order(self):

#         """ye update_order ke name se function hai"""

#         try:

#             orders = self.db.read(self.file)

#             oid = input("Enter order id: ")

#             for o in orders:

#                 if o["id"] == oid:

#                     o["item"] = input("Enter New item: ")
#                     o["qty"] = int(input("Enter New Quantity: "))
#                     o["price"] = int(input("Enter New price: "))

#                     self.db.write(self.file, orders)

#                     print("Order updated")

#                     return

#             print("Order not found")

#         except Exception as e:

#             log_error(e)





# from app.database.db import Data
# from app.logs.logger import log_error
# import uuid
# import datetime


# class OrderManage:

#     """YE ordermanage ke name se function hai"""

#     def __init__(self):
#         self.db = Data()
#         self.file = "app/database/orders.json"

#     def menu(self):

#         while True:
#             try:
#                 print("\n===== ORDER MENU =====")

#                 print("1 Add Order")
#                 print("2 View Orders")
#                 print("3 Update Order")
#                 print("4 Back")

#                 choice = input("please Enter  your choice: ")

#                 if not choice.isdigit():
#                     continue

#                 choice = int(choice)

#                 if choice == 1:
#                     self.add_order()

#                 elif choice == 2:
#                     self.view_orders()

#                 elif choice == 3:
#                     self.update_order()

#                 elif choice == 4:
#                     break

#             except Exception as e:
#                 log_error(e)

#     def add_order(self):

#         try:
#             orders = self.db.read(self.file)

#             print("\n===== ADD ORDER =====")

#             item = input("please Enter Item: ")
#             qty = int(input("please Enter Quantity: "))
#             price = int(input("please Enter Price: "))

#             total = qty * price  

#             payment = input("Payment Method (cash/upi): ").lower()  

#             order = {
#                 "id": str(uuid.uuid4())[:8],
#                 "item": item,
#                 "qty": qty,
#                 "price": price,
#                 "total": total,                     
#                 "payment_method": payment,          
#                 "date": datetime.datetime.now().strftime("%d-%m-%Y")  
#             }
#             orders.append(order)
#             self.db.write(self.file, orders)

#             print("Order Added Successfully")

#         except Exception as e:
#             log_error(e)

#     def view_orders(self):

#         try:
#             orders = self.db.read(self.file)

#             if not orders:
#                 print("No orders found")
#                 return

#             print("\n===== ORDER LIST =====")

#             for o in orders:
#                 print(
#                     f'ID: {o["id"]} | Item: {o["item"]} | '
#                     f'Qty: {o["qty"]} | Price: {o["price"]} | '
#                     f'Total: {o.get("total", o["qty"] * o["price"])} | '
#                     f'Payment: {o.get("payment_method", "N/A")} | '
#                     f'Date: {o.get("date", "N/A")}'
#                 )

#         except Exception as e:
#             log_error(e)

#     def update_order(self):

#         try:
#             orders = self.db.read(self.file)

#             oid = input("Enter Order ID: ")

#             for o in orders:

#                 if o["id"] == oid:

#                     print("Enter New Details")

#                     o["item"] = input("please enter Item: ")
#                     o["qty"] = int(input("please enter Quantity: "))
#                     o["price"] = int(input("please enter Price: "))

#                     o["total"] = o["qty"] * o["price"]   

#                     o["payment_method"] = input("Payment (cash/upi): ").lower()  

#                     self.db.write(self.file, orders)

#                     print(" Order Updated")
#                     return

#             print(" Order not found")

#         except Exception as e:
#             log_error(e)





from app.database.db import Data
from app.logs.logger import log_error
import uuid
import datetime


class OrderManage:

    """Order management system with validation and reporting support"""

    def __init__(self):
        self.db = Data()
        self.file = "app/database/orders.json"

    def menu(self):

        while True:
            try:
                print("\n===== ORDER MENU =====")

                print("1 Add Order")
                print("2 View Orders")
                print("3 Update Order")
                print("4 Back")

                choice = input("Enter your choice: ")

                if not choice.isdigit():
                    print("Invalid input")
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

                else:
                    print("Invalid choice")

            except Exception as e:
                log_error(e)

    def add_order(self):

        try:
            orders = self.db.read(self.file)

            print("\n===== ADD ORDER =====")

            item = input("Enter Item: ").strip()

            qty_input = input("Enter Quantity: ")
            price_input = input("Enter Price: ")

            if not qty_input.isdigit() or not price_input.isdigit():
                print("Invalid number input")
                return

            qty = int(qty_input)
            price = int(price_input)

            total = qty * price

            payment = input("Payment Method (cash/upi): ").strip().lower()

            if payment not in ["cash", "upi"]:
                print("Invalid payment method")
                return

            order = {
                "id": str(uuid.uuid4())[:8],
                "item": item,
                "qty": qty,
                "price": price,
                "total": total,
                "payment_method": payment,
                "date": datetime.datetime.now().strftime("%d-%m-%Y")
            }

            orders.append(order)
            self.db.write(self.file, orders)

            print(" Order Added Successfully")

        except Exception as e:
            log_error(e)

    def view_orders(self):

        try:
            orders = self.db.read(self.file)

            if not orders:
                print("No orders found")
                return

            print("\n===== ORDER LIST =====")

            for o in orders:
                print(
                    f'ID: {o["id"]} | Item: {o["item"]} | '
                    f'Qty: {o["qty"]} | Price: {o["price"]} | '
                    f'Total: {o.get("total", o["qty"] * o["price"])} | '
                    f'Payment: {o.get("payment_method", "N/A")} | '
                    f'Date: {o.get("date", "N/A")}'
                )

        except Exception as e:
            log_error(e)

    def update_order(self):

        try:
            orders = self.db.read(self.file)

            oid = input("Enter Order ID: ").strip()

            for o in orders:

                if o["id"] == oid:

                    print("\nEnter New Details")

                    item = input("Enter Item: ").strip()

                    qty_input = input("Enter Quantity: ")
                    price_input = input("Enter Price: ")

                    if not qty_input.isdigit() or not price_input.isdigit():
                        print("Invalid number input")
                        return

                    qty = int(qty_input)
                    price = int(price_input)

                    payment = input("Payment (cash/upi): ").strip().lower()

                    if payment not in ["cash", "upi"]:
                        print("Invalid payment method")
                        return

                    o["item"] = item
                    o["qty"] = qty
                    o["price"] = price
                    o["total"] = qty * price
                    o["payment_method"] = payment
                    o["date"] = datetime.datetime.now().strftime("%d-%m-%Y")

                    self.db.write(self.file, orders)

                    print(" Order Updated Successfully")
                    return

            print(" Order not found")

        except Exception as e:
            log_error(e)











































































