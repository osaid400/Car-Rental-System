# ==========================================
#  CAR RENTAL SYSTEM
# Author: Muhammad Abdullah Farooq
# Language: Python 3
# ===========================================  

print("============ Welcome to Car Rental System =============")


import sys
import json
import os
from datetime import datetime


class Car:
    def __init__(self, car_id, brand, model, category, price_per_day, available=None):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.category = category
        self.price_per_day = price_per_day
        self.available = available

    def to_dict(self):
        return {
            "Car ID": self.car_id, 
            "Car brand": self.brand, 
            "Model": self.model,
            "Category": self.category, 
            "Price per day": self.price_per_day,
            "Available": self.available
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["Car ID"], 
            data["Car brand"], 
            data["model"], 
            data["Category"], 
            data["Price per day"], 
            data["Available"]
        )


class User:
    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role


class CarRentalManager():

    def __init__(self):
        self.cars_file = "cars.json"
        self.booking_file = "car_booking.json"
        self.history_file = "car_booking_history.json"
        self.receipt_dir = "car_receipts"
        
        self.cars = []
        self.booking = []
        self.booking_history = []
        self.users = [User("admin", "12345", "Admin")]

        self.load_cars()
        self.load_booking()
        self.load_booking_history()

    def _normalize_car(self, c): 
        return Car.from_dict(c) if isinstance(c, dict) else c
    
    def _find_car(self, car_id): 
        return next((c for c in self.cars if c.car_id == car_id), None)

    def load_cars(self):
        if os.path.exists(self.cars_file):
            with open(self.cars_file, "r") as file: 
                data = json.load(file)
            self.cars = [self._normalize_car(c) for c in data]
        else:
            self.cars = []
            self.save_cars()

    def save_cars(self):
        with open(self.cars_file, "w") as file: 
            json.dump([c.to_dict() for c in self.cars], file, indent=4)

    def load_booking(self):
        self.booking = json.load(open(self.booking_file)) if os.path.exists(self.booking_file) else []

    def save_booking(self):
        with open(self.booking_file, "w") as file: 
            json.dump(self.booking, file, indent=4)

    def load_booking_history(self):
        self.booking_history = json.load(open(self.booking_history_file)) if os.path.exists(self.booking_history_file) else []
    
    def save_booking_history(self):
        with open(self.booking_history_file, "w") as file: 
            json.dump(self.booking_history, file, indent=4)
    
    @staticmethod
    def format_currency(amount): 
        return f"Rs. {amount:,.2f}"

    def admin_login(self):
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        user = next((u for u in self.users if u.username.lower() == username.lower()), None)
        if user and user.password == password:
            print("Admin login successful!")
            return True

        print("Invalid credentials! Access denied.")
        return False

    def admin_menu(self):
        while True:
            print("\n===================== ADMIN PANEL ======================")
            print("1. View Cars")
            print("2. Add New Car")
            print("3. Update Car Details")
            print("4. Remove Car")
            print("5. View Booking History")
            print("6. View Sales Report")
            print("0. Exit Admin Panel")
            print("=========================================================")

            try:
                choice = int(input("Enter option number: "))
            except ValueError:
                print("Invalid Choice! Please enter a number.")
                continue

            if choice == 1:
                self.view_Cars()
            elif choice == 2:
                self.add_new_Car()
            elif choice == 3:
                self.update_Car()
            elif choice == 4:
                self.remove_Car()
            elif choice == 5:
                self.view_booking_history()
            elif choice == 6:
                self.view_sales()
            elif choice == 0:
                print("Exiting Admin panel...")
                return
            else:
                print("Invalid choice! Please try again.")
    
    def customer_menu(self):
        while True:
            print("\n=================== CUSTOMER MENU =====================")
            print("=============== Select the Option (0-8) ===============")
            print("1. View Cars")
            print("2. Search Car")
            print("3. Rent Car")
            print("4. View My Booking")
            print("5. Update Booking ")
            print("6. Cancel Booking")
            print("7. Calculate Bill")
            print("8. Advanced Payment Checkout")
            print("9. Return Car")
            print("0. Exit")
            print("========================================================")
            
            try: 
                choice = int(input("Enter the Number: "))
            except ValueError:
                print("Invalid! Chosse between 0 - 9")
                continue

            if choice == 1:
                self.view_Cars()
            elif choice == 2: 
                self.search_Car()
            elif choice == 3: 
                self.book_Car()
            elif choice == 4: 
                self.view_my_booking()
            elif choice == 5: 
                self.update_booking()
            elif choice == 6: 
                self.cancel_booking()
            elif choice == 7: 
                self.calculate_bill()
            elif choice == 8: 
                self.checkout()
            elif choice == 9: 
                self.return_car()
            elif choice == 0: 
                return
            else:
                print("Invalid!")

    def calculate_gst(self, grand_total):
        gst_rate = 0.05
        gst_amount = grand_total * gst_rate
        total_with_gst = grand_total + gst_amount
        return total_with_gst, gst_amount

    def apply_discount(self, grand_total):
        if grand_total >= 25000:
            discount = 0.10
        elif grand_total >= 15000:
            discount = 0.05
        else:
            discount = 0.0

        discounted_total = grand_total * (1 - discount)
        return discounted_total, discount

    def payment_method(self):
        print("\n==================== PAYMENT METHOD ====================")
        print("1. Cash")
        print("2. Card")
        print("3. Mobile Payment")
        print("========================================================")

        payment_choice = input("Enter your choice (1, 2, or 3): ").strip()

        if payment_choice == "1":
            return "Cash"
        if payment_choice == "2":
            return "Card"
        if payment_choice == "3":
            return "Mobile Payment"

        print("Invalid choice! Defaulting to 'Cash'.")
        return "Cash"

    def view_sales(self):
        if not self.booking_history:            
            print("\n==================== SALES REPORT ====================")
            print("No sales data available.")
            print("=======================================================")
            return

        total_revenue = sum(booking_record.get("Grand Total", 0) for booking_record in self.booking_history)
        total_bookings = len(self.booking_history)

        print("\n==================== SALES REPORT ====================")
        print(f"Total Bookings : {total_bookings}")
        print(f"Total Revenue  : Rs. {total_revenue:.2f}")
        print("=======================================================")

    def view_booking_history(self):
        if not self.booking_history:
            print("\n==================== BOOKING HISTORY ====================")
            print("No booking history available.")
            print("==========================================================")
            return

        print("\n========================================= BOOKING HISTORY =========================================")
        for idx, rec in enumerate(self.booking_history, start=1):
            phone = rec.get('Phone', '').strip()
            if not phone:
                phone = "N/A"

            print(f"Receipt No    : {rec.get('Receipt No')}")
            print(f"Customer Name : {rec.get('Customer Name')}")
            print(f"Phone         : {phone}")
            print(f"Date & Time   : {rec.get('Date')} {rec.get('Time')}")
            print(f"Payment Method: {rec.get('Payment Method', 'N/A')}")

            print("  " + "-" * 75)
            print(f"  Grand Total : {self.format_currency(rec.get('Grand Total', 0))}")
            print("=" * 83)

    def get_next_receipt_number(self):
        if not os.path.exists("customer_receipts"):
            os.makedirs("customer_receipts")

        receipt_files = [name for name in os.listdir("customer_receipts") if name.startswith("receipt_") and name.endswith(".txt")]
        receipt_numbers = []
        for filename in receipt_files:
            try:
                receipt_numbers.append(int(filename[len("receipt_"):-4]))
            except ValueError:
                continue
        if receipt_numbers:
            return max(receipt_numbers) + 1
        return 1001
 
    def calculate_fuel_charges(self, total_amount):
        fuel_charge_rate = 0.05
        fuel_charges = total_amount * fuel_charge_rate
        return fuel_charges

    def calculate_insurance(self, total_amount):
        insurance_rate = 0.02
        insurance = total_amount * insurance_rate
        return insurance

    def print_booking_summary(self, booking_list):
        subtotal = 0
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("Car ID", "Car Name", "Car Brand", "Car Model", "Category", "Price Per Day", "Subtotal"))
        print("=" * 130)

        for Car in booking_list:
            car_subtotal = Car["Price Per Day"] * Car.get("Rental Days", 1)
            subtotal += car_subtotal
            print("{:<15} {:<24} {:<15} {:>15} {:>12} {:>18}".format(
                Car["Car ID"],
                Car["Car Name"],
                Car["Car Brand"],
                Car["Car Model"],
                Car["Category"],
                self.format_currency(Car["Price Per Day"]),
            ))

        # Calculations
        discounted_total, discount_rate = self.apply_discount(subtotal)
        discount_amount = subtotal - discounted_total
        grand_total, gst_amount = self.calculate_gst(discounted_total)
        fuel_charges = self.calculate_fuel_charges(discounted_total)
        insurance_charges = self.calculate_insurance(discounted_total)

        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Subtotal:", self.format_currency(subtotal)))
        
        if discount_rate > 0:
            print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", f"Discount ({int(discount_rate*100)}%):", f"-{self.format_currency(discount_amount)}"))
            print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "After Discount:", self.format_currency(discounted_total)))
            
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "GST (5%):", f"+{self.format_currency(gst_amount)}"))
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Fuel Charges (5%):", f"+{self.format_currency(fuel_charges)}"))
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Insurance (2%):", f"+{self.format_currency(insurance_charges)}"))
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "GRAND TOTAL:", self.format_currency(grand_total)))
        print("=" * 130)
        
        return grand_total

    def calculate_bill(self):
        if not self.booking:
            print("=====================================================================================================================")
            print("---------------------------------------------------- No Booking! ----------------------------------------------------")
            print("=====================================================================================================================")
            return 0

        print("\n=============================================== BILL DETAILS ===============================================")
        return self.print_booking_summary(self.booking)
    
    def remove_car(self):
        print("\n===================== REMOVE CAR =====================")
        try:
            car_id = int(input("Enter car ID to remove: "))
        except ValueError:
            print("Invalid car ID!")
            return

        car = self._find_car(car_id)
        if not car:
            print("car not found!")
            return

        self.cars.remove(car)
        self.save_cars()
        print("car Removed Successfully!")

    def exit_system(self):
        print("===================================================")
        print("Thank you for Booking Cars with Us!")
        print("Good Bye! Have a nice day!")
        print("Exiting the Car Ticket Booking System...")
        print("===================================================")
        input("Press Enter to close window!")
        sys.exit()
 
    def view_cars(self):
        if not cars:
            print("No cars available!")
            return

        print("="*100)
        print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<12}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
        print("="*100)
        for car in cars:
            print("{:<10} {:<12} {:<16} {:<20} {:<15} {:<12}".format(
                car.get("Car ID", ""),
                car.get("Brand", ""),
                car.get("Model", ""),
                car.get("Category", ""),
                car.get("Status", ""),
                self.format_currency(car.get("Price Per Day", 0))
            ))
        print("="*100)

    def search_car(self):
        while True:
            print("Search by:\n1. Car ID\n2. Car Category\n3. Car Brand")
            search_choice = input("Enter your choice: ").strip()
            print()

            if search_choice == "1":
                while True:
                    try:
                        search_id = int(input("Enter the Car ID: ").strip())
                        break
                    except ValueError:
                        print("Invalid Car ID! Please enter a number.")
                
                if search_id <= 0:
                    print("Enter a valid Car ID!")
                    continue

                car = next((car for car in cars if car["Car ID"] == search_id), None)
                if not car:
                    print("No Cars found with that Car ID.")
                    return

                print("="*100)
                print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<12}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
                print("="*100)
                print("{:<10} {:<12} {:<16} {:<20} {:<20} {:<12}".format(
                    car.get("Car ID", ""),
                    car.get("Brand", ""),
                    car.get("Model", ""),
                    car.get("Category", ""),
                    car.get("Status", ""),
                    self.format_currency(car.get("Price Per Day", 0))
                    ))
                print("="*100)
                return
        
            if search_choice == "2":
                search_car_category = input("Enter the Car Category to search: ").strip()
                if not search_car_category:
                    print("Please enter a valid Car Category.")
                    return

                results = [car for car in cars if search_car_category.lower() in car["Category"].lower()]
                if not results:
                    print("No Cars found with that category.")
                    return

                print("="*100)
                print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<12}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
                print("="*100)
                for car in results:
                    print("{:<10} {:<12} {:<16} {:<20} {:<20} {:<12}".format(
                        car.get("Car ID", ""),
                        car.get("Brand", ""),
                        car.get("Model", ""),
                        car.get("Category", ""),
                        car.get("Status", ""),
                        self.format_currency(car.get("Price Per Day", 0))
                    ))
                print("="*100)
                return

            if search_choice == "3":
                search_car_brand = input("Enter the Car Brand to search: ").strip()
                if not search_car_brand:
                    print("Please enter a valid Car Brand.")
                    return

                results = [car for car in cars if search_car_brand.lower() in car["Brand"].lower()]
                if not results:
                    print("No Cars found of that Brand!.")
                    return

                print("="*100)
                print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<12}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
                print("="*100)
                for car in results:
                    print("{:<10} {:<12} {:<16} {:<20} {:<20} {:<12}".format(
                        car.get("Car ID", ""),
                        car.get("Brand", ""),
                        car.get("Model", ""),
                        car.get("Category", ""),
                        car.get("Status", ""),
                        self.format_currency(car.get("Price Per Day", 0))
                    ))
                print("="*100)
                return

    def rent_car(self):
        global booking

        while True:
            try:
                car_id = int(input("Enter the Car ID to book: ").strip())
                break
            except ValueError:
                print("Invalid Car ID! Please enter a number.")

        if car_id <= 0:
            print("Enter a valid Car ID!")
            return

        car = next((r for r in cars if r["Car ID"] == car_id), None)
        if car is None:
            print("Car not found!")
            return

        if car.get("Status", "").lower() != "available":
            print("Car not available. Already booked!")
            return

        print("="*100)
        print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<12}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
        print("="*100)
        print("{:<10} {:<12} {:<16} {:<20} {:<20} {:<12}".format(
                car.get("Car ID", ""),
                car.get("Brand", ""),
                car.get("Model", ""),
                car.get("Category", ""),
                car.get("Status", ""),
                self.format_currency(car.get("Price Per Day", 0))
            ))
        print("="*100)

        date_format = "%d-%m-%Y"
        while True:
            pickup_date_str = input("Enter Pickup Date (DD-MM-YYYY): ").strip()
            return_date_str = input("Enter Return Date (DD-MM-YYYY): ").strip()
            try:
                pickup_date = datetime.strptime(pickup_date_str, date_format)
                return_date = datetime.strptime(return_date_str, date_format)
            except ValueError:
                print("Invalid date format. Please use DD-MM-YYYY.")
                continue

            days = (return_date - pickup_date).days
            if days <= 0:
                print("Return must be after Pickup. Please enter valid dates.")
                continue
            break

        total_price = car["Price Per Day"] * days

        booking_record = {
            "Car ID": car_id,
            "Car Model": car["Model"],
            "Car Category" : car["Category"],
            "Price Per Day": car["Price Per Day"],
            "Pickup Date": pickup_date_str,
            "Return Date": return_date_str,
            "Days": days,
            "Total Price": total_price
        }

        self.booking.append(booking_record)
        car["Status"] = "Booked"
    
        self.save_cars()
        self.save_booking()

        print(self.print_booking_summary)

    def update_booking(self):
        global booking, cars

        if not booking:
            print("="*120)
            print("------------------------------------------ Booking is Empty! Nothing to Update ------------------------------------------")
            print("="*120)
            return

        try:
            car_id = int(input("Enter the Car ID to update: ").strip())
        except ValueError:
            print("Invalid Car ID! Please enter a number.")
            return

        booking_index = next((i for i, r in enumerate(booking) if r["Car ID"] == car_id), None)
        if booking_index is None:
            print("Car not found in current booking.")
            return

        booking_record = booking[booking_index]
        current_car = next((c for c in cars if c["Car ID"] == booking_record["Car ID"]), None)

        print()
        print("=" * 120)
        print("--------------------------------------------- Current Booking Details --------------------------------------------")
        print("=" * 120)
        print("{:<10} {:<20} {:<20} {:<20} {:<18} {:<18} {:>6}".format(
            "Car ID", "Car Model", "Car Category", "Price Per Day", "Pickup Date", "Return Date", "Days"))
        print("=" * 120)

        rec = booking_record
        print("{:<10} {:<20} {:<20} {:<20} {:<18} {:<18} {:>6}".format(
            rec.get("Car ID", ""),
            rec.get("Car Model", ""),
            rec.get("Car Category", ""),
            self.format_currency(rec.get("Price Per Day", 0)),
            rec.get("Pickup Date", ""),
            rec.get("Return Date", ""),
            rec.get("Days", 0)
        ))
        print("-" * 120)
        print("{:>65}".format("Total: " + self.format_currency(rec.get("Total Price", 0))))
        print("=" * 120)
        print()

        print("What would you like to update?\n1. Dates\n2. Change Car\n3. Cancel")
        choice = input("Enter your choice (1-3): ").strip()

        date_format = "%d-%m-%Y"

        if choice == "1":
            while True:
                pickup_date_str = input("Enter new Pickup Date (DD-MM-YYYY): ").strip()
                return_date_str = input("Enter new Return Date (DD-MM-YYYY): ").strip()
                try:
                    pickup_date = datetime.strptime(pickup_date_str, date_format)
                    return_date = datetime.strptime(return_date_str, date_format)
                except ValueError:
                    print("Invalid date format. Please use DD-MM-YYYY.")
                    continue

                days = (return_date - pickup_date).days
                if days <= 0:
                    print("Return must be after Pickup. Please enter valid dates.")
                    continue
                break

            booking_record["Pickup Date"] = pickup_date_str
            booking_record["Return Date"] = return_date_str
            booking_record["Days"] = days
            booking_record["Total Price"] = booking_record.get("Price Per Day", 0) * days

            print(f"Booking dates updated for Car {booking_record['Car ID']}. New days: {days}.")

        elif choice == "2":
            available_cars = [c for c in cars if c.get("Status", "").lower() == "available"]
            if not available_cars:
                print("No available cars to change to.")
                return

            print("Available cars:")
            print("=" * 120)
            print("{:<10} {:<20} {:<18} {:<20} {:<20} {:<10}".format("Car ID", "Brand", "Model" ,"Category" ,"Status", "Price Per Day"))
            print("="*120)
            for c in available_cars:
                print("{:<10} {:<20} {:<18} {:<20} {:<20} {:>10}".format(
                    c.get("Car ID", ""),
                    c.get("Brand", ""),
                    c.get("Model", ""),
                    c.get("Category", ""),
                    c.get("Status", ""),
                    self.format_currency(c.get("Price Per Day", 0))
                ))
            print("=" * 120)
            print()

            try:
                new_car_id = int(input("Enter new Car ID to switch to: ").strip())
            except ValueError:
                print("Invalid Car ID! Please enter a number.")
                return

            if new_car_id == booking_record.get("Car ID"):
                print("Selected the same Car. No changes made.")
                return

            new_car = next((c for c in cars if c["Car ID"] == new_car_id and c.get("Status", "").lower() == "available"), None)
            if new_car is None:
                print("Selected Car is not available or does not exist.")
                return

            if current_car:
                current_car["Status"] = "Available"
            new_car["Status"] = "Booked"

            booking_record["Car ID"] = new_car["Car ID"]
            booking_record["Car Model"] = new_car.get("Model", "")
            booking_record["Car Category"] = new_car.get("Category", "")
            booking_record["Price Per Day"] = new_car.get("Price Per Day", 0)
            days = booking_record.get("Days", 0)
            booking_record["Total Price"] = booking_record.get("Price Per Day", 0) * days

            print(f"Booking updated. Now booked Car {new_car_id} for {days} day(s).")

        else:
            print("Update cancelled.")
            return

        booking[booking_index] = booking_record
        self.save_cars()
        self.save_booking()

    def cancel_booking(self):
        global booking, cars

        if not booking:
            print("=" * 120)
            print("----------------------------------------------- No Booking to Cancel ----------------------------------------------")
            print("=" * 120)        
            return

        try:
            car_id = int(input("Enter the Car ID to cancel booking: ").strip())
        except ValueError:
            print("Invalid Car ID! Please enter a number.")
            return

        booking_index = next((i for i, c in enumerate(booking) if c["Car ID"] == car_id), None)
        if booking_index is None:
            print("No booking found for that Car ID.")
            return

        rec = booking[booking_index]
        print()
        print("-------------------------------------------- Cancel Booking - Confirm -------------------------------------------")
        print("=" * 120)
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            "Car ID", "Model", "Category", "Price/Day", "Pickup Date", "Return Date", "Days", "Total"))
        print("="*120)
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            rec.get("Car ID", ""),
            rec.get("Car Model", ""),
            rec.get("Car Category", ""),
            self.format_currency(rec.get("Price Per Day", 0)),
            rec.get("Pickup Date", ""),
            rec.get("Return Date", ""),
            rec.get("Days", 0),
            self.format_currency(rec.get("Total Price", 0))
        ))
        print("=" * 120)

        confirm = input("Are you sure you want to cancel this booking? (y/n): ").strip().lower()
        if confirm not in ("y", "yes"):
            print("Cancellation aborted. Booking remains unchanged.")
            return

        record = booking.pop(booking_index)
        car = next((c for c in cars if c["Car ID"] == car_id), None)
        if car:
            car["Status"] = "Available"

        self.save_cars()
        self.save_booking()

        print()
        print("----------------------------------------------- Booking cancelled: -----------------------------------------------")
        print("=" * 120)
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            "Car ID", "Model", "Category", "Price/Day", "Pickup Date", "Return Date", "Days", "Total"))
        print("="*120)
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            record.get("Car ID", ""),
            record.get("Car Model", ""),
            record.get("Car Category", ""),
            self.format_currency(record.get("Price Per Day", 0)),
            record.get("Pickup Date", ""),
            record.get("Return Date", ""),
            record.get("Days", 0),
            self.format_currency(record.get("Total Price", 0))
        ))

        print("-" * 120)
        print("{:>65}".format("Refund/Total freed: " + self.format_currency(record.get("Total Price", 0))))
        print("{:>30}".format(f"Car {car_id} booking cancelled successfully."))
        print("=" * 120)
        print()

    def _calculate_subtotal(self, booking_list):
        return sum(item["Price Per Day"] * item["Days"] for item in booking_list)

    def _generate_receipt_lines(self, receipt_no, name, phone, booking_list, subtotal, discounted_total, discount_rate, gst_amount, fuel_charges, insurance_charges, grand_total, payment):
        lines = []
        lines.append("=" * 85)
        lines.append("{:^85}".format("CAR RENTAL - RECEIPT"))
        lines.append("=" * 85)
        lines.append(f"Receipt No        : {receipt_no}")
        lines.append(f"Customer Name     : {name}")
        lines.append(f"Phone             : {phone if phone else 'Not Available'}")
        lines.append(f"Date & Time       : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        lines.append(f"Payment Method    : {payment}")
        lines.append("-" * 85)
        lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format("ID", "Car Model", "Days", "Price", "Subtotal"))
        lines.append("-" * 85)
    
        all_seat_codes = []
        for item in booking_list:
            sub = item["Price Per Day"] * item["Days"]
            lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format(
                item["Car ID"], 
                item["Car Model"][:20], 
                item["Days"],
                self.format_currency(item["Price Per Day"]), 
                self.format_currency(sub)
            ))
            all_seat_codes.extend(item['Seat Numbers'])
    
        lines.append("-" * 85)
        lines.append(f"Seats Code: {', '.join(all_seat_codes)}")
        lines.append("-" * 85)
        
        lines.append("{:>68} {:>15}".format("Subtotal:", self.format_currency(subtotal)))
        if discount_rate > 0:
            lines.append("{:>68} -{:>14}".format(f"Discount ({int(discount_rate*100)}%):", self.format_currency(subtotal - discounted_total)))
        lines.append("{:>68} {:>15}".format("After Discount:", self.format_currency(discounted_total)))
        lines.append("{:>68} +{:>14}".format("GST (5%):", self.format_currency(gst_amount)))
        lines.append("{:>68} +{:>14}".format("Fuel Charges:", self.format_currency(fuel_charges)))
        lines.append("{:>68} +{:>14}".format("Insurance Charges:", self.format_currency(insurance_charges)))
        lines.append("=" * 85)
        lines.append("{:>68} {:>15}".format("PAYMENT METHOD:", payment))
        lines.append("{:>68} {:>15}".format("GRAND TOTAL:", self.format_currency(grand_total)))
        lines.append("=" * 85)
        return "\n".join(lines)        

    def _save_receipt_to_file(self, receipt_no, bill_text):
        if not os.path.exists("customer_receipts"): 
            os.makedirs("customer_receipts")
        receipt_file = os.path.join("customer_receipts", f"receipt_{receipt_no}.txt")
        with open(receipt_file, "w", encoding="utf-8") as file: 
            file.write(bill_text)
        return receipt_file

    def _save_to_history(self, receipt_no, name, phone, booking_list, grand_total, payment):
        self.booking_history.append({
            "Receipt No": receipt_no, 
            "Customer Name": name, 
            "Phone": phone,
            "Date": datetime.now().strftime("%Y-%m-%d"), 
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Payment Method": payment,
            "Grand Total": grand_total
        })
        self.save_booking_history()

    def checkout(self):
        if not self.booking:
            print("=" * 50)
            print("No Booking!")
            print("=" * 50)
            return

        subtotal = self._calculate_subtotal(self.booking)
        discounted_total, discount_rate = self.apply_discount(subtotal)
        grand_total, gst_amount = self.calculate_gst(discounted_total)
        fuel_charges = 0  # Initialize fuel charges
        insurance_charges = 0  # Initialize insurance charges

        name = input("Enter customer name (leave blank for 'Guest'): ").strip() or "Guest"
        phone = input("Enter customer phone (optional): ").strip()
        payment = self.payment_method()

        print("\nBooking Summary:")
        self.print_booking_summary(self.booking)

        confirm = input(f"Proceed to checkout for {name}? (y/n): ").lower()
        if confirm != 'y': 
            print("Checkout cancelled.")
            return

        receipt_no = self.get_next_receipt_number()
        bill_text = self._generate_receipt_lines(
            receipt_no, name, phone, self.booking, 
            subtotal, discounted_total, discount_rate, 
            gst_amount, fuel_charges, insurance_charges, grand_total, payment
        )
    
        receipt_file = self._save_receipt_to_file(receipt_no, bill_text)
        self._save_to_history(receipt_no, name, phone, self.booking, grand_total, payment)

        self.booking.clear()
        self.save_booking()
    
        print("\n" + bill_text)
        print(f"\nReceipt saved to {receipt_file}")
        print("Thank you for Renting Cars with us!")


def main_menu():

    system = CarRentalManager()

    print("============ Welcome to Car Rental System =============")

    while True:
        print("\n============================= Main Menu ==============================")
        print("1. Booking as Customer")
        print("2. Login as Admin")
        print("0. Exit")
        print("======================================================================")

        choice = input("Enter your choice (1, 2, or 0): ").strip()

        if choice == "1": 
            system.customer_menu()
        elif choice == "2":
            if system.admin_login(): 
                system.admin_menu()        
        elif choice == "0":
            system.exit_system()
        else:
            print("Invalid choice! Please try again.")

main_menu()