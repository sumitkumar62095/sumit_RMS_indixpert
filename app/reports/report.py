
from app.database.db import Data
from app.logs.logger import log_error


class Report:

    """ye report ke name se class hai"""

    def __init__(self):
        self.db = Data()
        self.order_file = "app/database/orders.json"
        self.booking_file = "app/database/book.json"

    def generate_report(self):

        """ye generate report ke name se function hai"""

        try:
            orders = self.db.read(self.order_file)
            bookings = self.db.read(self.booking_file)

            print("\n===== REPORT =====")

            total_orders = len(orders)
            total_amount = 0
            cash = 0
            upi = 0

            
            print("\n--- ORDER DETAILS ---")

            for o in orders:

                item = o.get("item", "N/A")
                qty = o.get("qty", 0)
                total = o.get("total", qty * o.get("price", 0))
                payment = o.get("payment_method", "N/A")
                date = o.get("date", "N/A")

                print(
                    f'Item: {item} | Qty: {qty} | Total: {total} | '
                    f'Payment: {payment} | Date: {date}'
                )

                total_amount += total

                p = payment.strip().lower()

                if p == "cash":
                    cash += total
                elif p == "upi":
                    upi += total

           
            print("\n--- SUMMARY ---")
            print("Total Orders:", total_orders)
            print("Total Income:", total_amount)
            print("Cash:", cash)
            print("UPI:", upi)

            print("\n--- BOOKING DETAILS ---")

            for b in bookings:

                name = b.get("name", "N/A")
                seats = b.get("seats", "N/A")
                date = b.get("date", "N/A")

                print(
                    f'Name: {name} | Seats: {seats} | Date: {date}'
                )

            
            print("\n--- BOOKING SUMMARY ---")
            print("Total Bookings:", len(bookings))

            print("\n=========================")

        except Exception as e:
            print("ERROR:", e)
            log_error(e)