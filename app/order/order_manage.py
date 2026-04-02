

from app.database.db import Data
from app.logs.logger import log_error
import uuid
import datetime


class OrderManage:

    
    def __init__(self):
        self.db = Data()
        self.file = "app/database/orders.json"

    def menu(self):

        

        while True:
            try:
                print("\n=====____ ORDER MENU ___=====")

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

            print("\n=====____ ADD ORDER ____=====")

            item = input("Enter Item: ").strip()

            if not item.isalpha():

                print("enter only char")
                return
            
            qty_input = input("Enter Quantity: ")

            if not qty_input.isdigit():

                print("enter only digit")

                return
            
            price_input = input("Enter Price: ")
            if not price_input.isdigit():
                print("Enter only digits")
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

            print("\n=====____ ORDER LIST ____=====")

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

                    if not item.isalpha():

                        print("enter only char")

                        return
                    

                    qty_input = input("Enter Quantity: ")

                    if qty_input.isdigit():

                        print("enter only digit")

                        return
                    
                    qty_input=int(qty_input)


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


















































































































































