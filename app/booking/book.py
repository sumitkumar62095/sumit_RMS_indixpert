
from app.database.db import Data
from app.logs.logger import log_error
import uuid
import datetime


class Booking:
    
    def __init__(self):
        self.db = Data()
        self.file = "app/database/book.json"

    def add_booking(self):

        try:
            data = self.db.read(self.file)

            print("\n=====____ ADD BOOKING ____=====")

            
            name = input("Please Enter Your Name: ").title()
            if not name.replace(" ", "").isalpha():
                print("Only letters allowed")
                return

            
            mobile = input("please Enter your  Mobile No : ")

            if not mobile.isdigit():
                print("enter only digit")
                return
            mobile=int(mobile)

           
            address = input("please Enter your Address: ")

            if not address.isalpha():
                print("enter only char")

                return

            seats_input = input("Please Enter Number of Seats: ")
            if not seats_input.isdigit():
                print("Enter valid number")
                return

            seats = int(seats_input)

            
            date_input = input("Enter Booking Date (DD-MM-YYYY): ")

            try:
                booking_date = datetime.datetime.strptime(date_input, "%d-%m-%Y").date()
                today = datetime.datetime.now().date()

                
                if booking_date < today:
                    print("Booking not allowed for past date")
                    return

                
                if booking_date > today + datetime.timedelta(days=7):
                    print("Booking allowed only within 7 days")
                    return

            except:
                print("Invalid date format")
                return

            
            booking = {
                "booking_id": str(uuid.uuid4())[:8],
                "name": name,
                "mobile": mobile,
                "address": address,
                "seats": seats,
                "date": date_input
            }

            data.append(booking)
            self.db.write(self.file, data)

            print("\n Booking Confirmed")
            print("Booking ID:", booking["booking_id"])

        except Exception as e:
            print("Error:", e)
            log_error(e)

    def view_booking(self):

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
            print("Error:", e)
            log_error(e)







































































































































































































































