

import json

FILE = "app/database/menu.json"

class Menu:

    """ye menu ke name se class hai """

    def load(self):

        """ye load ke name se function hai"""
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []

    def save(self, data):

        """ye save ke name se function hai """
        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

    
    def show(self):

        """ye show ke name se function hai"""
        data = self.load()

        if not data:
            print(" No menu found")
            return

        print("\n" + "="*75)
        print("🍔🍕 ROYAL FLAVOR RESTAURANT 🍔🍕".center(75))
        print("="*75)

        categories = {}

        
        for item in data:
            cat = item["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)

        
        for cat, items in categories.items():
            print(f"\n🔹 {cat.upper()} ITEMS")
            print("-"*75)
            print(f'{"DISHES":<25} {"HALF":<15} {"FULL":<15}')
            print("-"*75)

            for item in items:
                print(f'{item["item_name"]:<25} ₹{item["half_price"]:<14} ₹{item["full_price"]:<14}')

        print("\n" + "="*75)

    
    def add(self):

        """ye add ke name se function hai"""
        data = self.load()

        item = {
            "item_id": input("Enter ID: "),
            "item_name": input("Enter Name: "),
            "category": input("Enter Category (veg/non-veg): "),
            "half_price": int(input("Enter Half Price: ")),
            "full_price": int(input("Enter Full Price: "))
        }

        data.append(item)
        self.save(data)
        print(" Item Added")

    
    def update(self):

        """ye update ke name se function hai"""
        data = self.load()

        item_id = input("Enter Item ID: ")

        for item in data:
            if item["item_id"] == item_id:
                item["item_name"] = input("New Name: ")
                item["half_price"] = int(input("New Half Price: "))
                item["full_price"] = int(input("New Full Price: "))

                self.save(data)
                print(" Updated")
                return

        print(" Item Not Found")

    def delete(self):

        """ye delete ke name se function hai"""
        
        data = self.load()

        item_id = input("Enter Item ID: ")

        for item in data:
            if item["item_id"] == item_id:
                data.remove(item)
                self.save(data)
                print(" Deleted")
                return

        print(" Item Not Found")































































































































