
from app.database.db import Data
from app.logs.logger import log_error
import uuid
import datetime


class Booking:
    """ye booking ke name se function hai"""

    def __init__(self):
        self.db = Data()
        self.file = "app/database/book.json"

    def add_booking(self):
        """ye add_booking ke name se function hai"""

        try:
            data = self.db.read(self.file)

            print("\n===== ADD BOOKING =====")

            name = input("please Enter your  Name: ")
            mobile = input("please Enter your  Mobile No : ")
            address = input("please Enter your Address: ")
            seats = input(" please Enter Number of Seats: ")
            if not seats.isdigit():
                print("Invalid seats")
                return

            seats = int(seats)


            date = input("Enter Booking Date (DD-MM-YYYY): ")

            booking = {
                "booking_id": str(uuid.uuid4())[:8],
                "name": name,
                "mobile": mobile,
                "address": address,
                "seats": seats,
                "date": date
            }

            data.append(booking)
            self.db.write(self.file, data)

            print("\n Booking Confmed")
            print("Booking ID:", booking["booking_id"])

        except Exception as e:
            print("error:", e)
            log_error(e)

    def view_booking(self):
        """ ye View booking  ke name se function hai"""

        try:
            data = self.db.read(self.file)

            if not data:
                print("No booking found")
                return

            print("\n===== BOOKING LIST =====")

            today = datetime.datetime.now().date()

            for b in data:
                booking_date = datetime.datetime.strptime(b["date"], "%d-%m-%Y").date()

                if booking_date >= today:
                    status = "ACTIVE"
                else:
                    status = "EXPIRED"

                print(
                    f'ID: {b["booking_id"]} | Name: {b["name"]} | '
                    f'Seats: {b["seats"]} | Mobile: {b["mobile"]} | '
                    f'Date: {b["date"]} | Status: {status}'
                )

        except Exception as e:
            print("error:", e)
            log_error(e)
























































































































