
from app.database.db import Data
from app.logs.logger import log_error
import datetime

class Billing:

    """ye billing ke name se class hai """

    def __init__(self):
        self.db = Data()
        self.file = "app/database/orders.json"

    def generate_bill(self):

        """ye generate bill ke name se function hai"""

        try:
            orders = self.db.read(self.file)

            if not orders:
                print("No order found")
                return

            print("\n" + "="*50)
            print("        🍔🍕 ROYAL FLAVOR RESTAURANT 🍕🍔")
            print("="*50)

            print("\n BILL REPORT\n")

            print(f'{"Item":<20} {"Qty":<5} {"Price":<8} {"Total":<10} {"Payment":<10}')
            print("-"*60)

            total_amount = 0

            for o in orders:
                name = o.get("item", "Unknown")
                qty = o.get("qty", 0)
                price = o.get("price", 0)
                total = o.get("total", price * qty)
                payment = o.get("payment_method", "N/A")   

                print(f'{name:<20} {qty:<5} ₹{price:<7} ₹{total:<10} {payment:<10}')
                total_amount += total

            print("-"*60)

            gst = total_amount * 0.05
            final_amount = total_amount + gst

            print(f'{"Subtotal":<30} ₹{total_amount}')
            print(f'{"GST (5%)":<30} ₹{gst:.2f}')
            print(f'{"Total Amount":<30} ₹{final_amount:.2f}')

            print("-"*60)

            print("Date:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

            print("\n🙏 Thank You ")
            print("="*50)

        except Exception as e:
            print("ERROR:", e)
            log_error(e)


































































































