# ============================================
# MODULE: MANAGER (Business Logic & Database)
# ============================================

import os
import json
from datetime import datetime
from src.models import Car, User


class CarRentalManager:
    def __init__(self):
        self.data_dir = "data"
        self.receipt_dir = "customer_receipts"
        
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        if not os.path.exists(self.receipt_dir):
            os.makedirs(self.receipt_dir)

        self.cars_file = os.path.join(self.data_dir, "cars.json")
        self.users_file = os.path.join(self.data_dir, "users.json")
        self.booking_file = os.path.join(self.data_dir, "car_booking.json")
        self.history_file = os.path.join(self.data_dir, "car_booking_history.json")
        
        self.cars = []
        self.users = []
        self.booking = []
        self.booking_history = []
        self.current_user = None

        self.load_cars()
        self.load_users()
        self.load_booking()
        self.load_booking_history()

    def _find_car(self, car_id): 
        return next((c for c in self.cars if c.car_id == car_id), None)

    def load_cars(self):
        if os.path.exists(self.cars_file):
            try:
                with open(self.cars_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
                self.cars = [Car.from_dict(c) for c in data if isinstance(c, dict)]
            except Exception:
                self.cars = []
        
        if not self.cars:
            self.cars = self._get_default_cars()
            self.save_cars()

    def _get_default_cars(self):
        sample_cars = [
            (101, "Toyota", "Corolla", "Sedan", 8000),
            (102, "Honda", "Civic", "Sedan", 9500),
            (103, "Suzuki", "Alto", "Hatchback", 4000),
            (104, "Toyota", "Yaris", "Sedan", 7000),
            (105, "Kia", "Sportage", "SUV", 15000),
            (106, "Hyundai", "Tucson", "SUV", 14500),
            (107, "Toyota", "Fortuner", "SUV", 25000),
            (108, "Honda", "City", "Sedan", 7500),
            (109, "Suzuki", "Wagon R", "Hatchback", 4500),
            (110, "Suzuki", "Cultus", "Hatchback", 4800),
            (111, "Audi", "A4", "Luxury", 35000),
            (112, "BMW", "5 Series", "Luxury", 45000),
            (113, "Mercedes-Benz", "C-Class", "Luxury", 40000),
            (114, "Toyota", "Land Cruiser", "SUV", 50000),
            (115, "Hyundai", "Elantra", "Sedan", 9000),
            (116, "MG", "HS", "SUV", 16000),
            (117, "Changan", "Alsvin", "Sedan", 6500),
            (118, "Proton", "Saga", "Sedan", 6000),
            (119, "Haval", "H6", "SUV", 17000),
            (120, "Kia", "Picanto", "Hatchback", 5000),
            (121, "Toyota", "Hiace", "Van", 18000),
            (122, "Suzuki", "Swift", "Hatchback", 6000),
            (123, "Daihatsu", "Mira", "Hatchback", 4200),
            (124, "Lexus", "RX", "Luxury", 48000),
            (125, "Porsche", "Panamera", "Luxury", 75000),
        ]
        return [Car(c[0], c[1], c[2], c[3], c[4], "Available") for c in sample_cars]

    def save_cars(self):
        with open(self.cars_file, "w", encoding="utf-8") as file: 
            json.dump([c.to_dict() for c in self.cars], file, indent=4)

    def load_users(self):
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
                self.users = [User.from_dict(u) for u in data if isinstance(u, dict)]
            except Exception:
                self.users = []
        
        if not any(u.username.lower() == "admin" for u in self.users):
            admin_user = User("admin", User.hash_password("12345"), "Admin")
            self.users.append(admin_user)
            self.save_users()

    def save_users(self):
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump([u.to_dict() for u in self.users], file, indent=4)

    def load_booking(self):
        if os.path.exists(self.booking_file):
            try:
                with open(self.booking_file, "r", encoding="utf-8") as file:
                    self.booking = json.load(file)
            except Exception:
                self.booking = []
        else:
            self.booking = []

    def save_booking(self):
        with open(self.booking_file, "w", encoding="utf-8") as file: 
            json.dump(self.booking, file, indent=4)

    def load_booking_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as file:
                    self.booking_history = json.load(file)
            except Exception:
                self.booking_history = []
        else:
            self.booking_history = []
    
    def save_booking_history(self):
        with open(self.history_file, "w", encoding="utf-8") as file: 
            json.dump(self.booking_history, file, indent=4)
    
    @staticmethod
    def format_currency(amount): 
        return f"Rs. {amount:,.2f}"

    def register_customer(self, username, password):
        if not username:
            return False, "Username cannot be empty!"
        if any(u.username.lower() == username.lower() for u in self.users):
            return False, "Username already exists! Try logging in."
        if not password:
            return False, "Password cannot be empty!"

        new_user = User(username, User.hash_password(password), "Customer")
        self.users.append(new_user)
        self.save_users()
        return True, "Registration successful! You can now log in."

    def customer_login(self, username, password):
        hashed_pwd = User.hash_password(password)
        user = next((u for u in self.users if u.username.lower() == username.lower() and u.password_hash == hashed_pwd and u.role == "Customer"), None)
        if user:
            self.current_user = user
            return True
        return False

    def admin_login(self, username, password):
        hashed_pwd = User.hash_password(password)
        user = next((u for u in self.users if u.username.lower() == username.lower() and u.password_hash == hashed_pwd and u.role == "Admin"), None)
        if user:
            return True
        return False

    def add_new_car(self, car_id, brand, model, category, price):
        if self._find_car(car_id):
            return False, "Car ID already exists!"
        if price < 0:
            return False, "Price per day cannot be negative."
        
        new_car = Car(car_id, brand, model, category, price)
        self.cars.append(new_car)
        self.save_cars()
        return True, "Car added successfully!"

    def update_car_details(self, car_id, brand, model, category, price):
        car = self._find_car(car_id)
        if not car:
            return False, "Car not found!"
        if brand:
            car.brand = brand
        if model:
            car.model = model
        if category:
            car.category = category
        if price is not None:
            if price < 0:
                return False, "Price per day cannot be negative."
            car.price_per_day = price
        self.save_cars()
        return True, "Car updated successfully!"

    def remove_car(self, car_id):
        car = self._find_car(car_id)
        if not car:
            return False, "Car not found!"
        if any(b.get("Car ID") == car_id for b in self.booking):
            return False, "Cannot remove car! It is currently associated with active bookings."

        self.cars.remove(car)
        self.save_cars()
        return True, "Car Removed Successfully!"

    def return_car(self, booking_id):
        booking_record = next((b for b in self.booking if b.get("Booking ID") == booking_id), None)
        if not booking_record:
            return False, "Active booking not found with this Booking ID."

        car_id = booking_record["Car ID"]
        car = self._find_car(car_id)

        self.booking.remove(booking_record)
        remaining_car_bookings = [b for b in self.booking if b["Car ID"] == car_id]
        if not remaining_car_bookings and car:
            car.available = "Available"

        self.save_cars()
        self.save_booking()
        return True, f"Booking {booking_id} returned successfully! Car status updated."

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

    def get_next_receipt_number(self):
        receipt_files = [name for name in os.listdir(self.receipt_dir) if name.startswith("receipt_") and name.endswith(".txt")]
        receipt_numbers = []
        for filename in receipt_files:
            try:
                receipt_numbers.append(int(filename[len("receipt_"):-4]))
            except ValueError:
                continue
        return max(receipt_numbers) + 1 if receipt_numbers else 1001

    def get_next_booking_id(self):
        if not self.booking:
            return "B-101"
        ids = []
        for b in self.booking:
            b_id = b.get("Booking ID", "B-100")
            try:
                num = int(b_id.replace("B-", ""))
                ids.append(num)
            except ValueError:
                pass
        return f"B-{max(ids) + 1}" if ids else "B-101"

    def calculate_fuel_charges(self, total_amount):
        return total_amount * 0.05

    def calculate_insurance(self, total_amount):
        return total_amount * 0.02

    def is_date_overlapping(self, car_id, new_start, new_end, exclude_booking_id=None):
        for item in self.booking:
            if item["Car ID"] == car_id:
                if exclude_booking_id and item.get("Booking ID") == exclude_booking_id:
                    continue
                exist_start = datetime.strptime(item["Pickup Date"], "%d-%m-%Y")
                exist_end = datetime.strptime(item["Return Date"], "%d-%m-%Y")
                if max(exist_start, new_start) <= min(exist_end, new_end):
                    return True
        return False

    def compute_totals(self, booking_list):
        subtotal = sum(item["Price Per Day"] * item["Days"] for item in booking_list)
        discounted_total, discount_rate = self.apply_discount(subtotal)
        total_with_gst, gst_amount = self.calculate_gst(discounted_total)
        fuel_charges = self.calculate_fuel_charges(discounted_total)
        insurance_charges = self.calculate_insurance(discounted_total)
        final_grand_total = total_with_gst + fuel_charges + insurance_charges
        return (subtotal, discounted_total, discount_rate, total_with_gst, gst_amount, fuel_charges, insurance_charges, final_grand_total)

    def rent_car(self, car_id, pickup_date_str, return_date_str):
        car = self._find_car(car_id)
        if car is None:
            return False, "Car not found!"

        date_format = "%d-%m-%Y"
        try:
            pickup_date = datetime.strptime(pickup_date_str, date_format)
            return_date = datetime.strptime(return_date_str, date_format)
        except ValueError:
            return False, "Invalid date format. Please use DD-MM-YYYY."

        if pickup_date.date() < datetime.now().date():
            return False, "Pickup date cannot be in the past."

        days = (return_date - pickup_date).days
        if days <= 0:
            return False, "Return date must be after pickup date."

        if self.is_date_overlapping(car_id, pickup_date, return_date):
            return False, "Car is already booked for these dates! Choose different dates or another car."

        booking_id = self.get_next_booking_id()
        total_price = car.price_per_day * days
        booking_record = {
            "Booking ID": booking_id,
            "Username": self.current_user.username,
            "Car ID": car_id,
            "Car Model": car.model,
            "Car Category": car.category,
            "Price Per Day": car.price_per_day,
            "Pickup Date": pickup_date_str,
            "Return Date": return_date_str,
            "Days": days,
            "Total Price": total_price
        }

        self.booking.append(booking_record)
        car.available = "Booked"
    
        self.save_cars()
        self.save_booking()
        return True, booking_id

    def update_booking(self, booking_id, pickup_date_str, return_date_str):
        user_bookings = [b for b in self.booking if b.get("Username") == self.current_user.username]
        booking_record = next((b for b in user_bookings if b.get("Booking ID") == booking_id), None)
        
        if not booking_record:
            return False, "Booking ID not found or unauthorized access."

        date_format = "%d-%m-%Y"
        try:
            pickup_date = datetime.strptime(pickup_date_str, date_format)
            return_date = datetime.strptime(return_date_str, date_format)
            days = (return_date - pickup_date).days
            if days <= 0:
                return False, "Invalid date range."

            if self.is_date_overlapping(booking_record["Car ID"], pickup_date, return_date, exclude_booking_id=booking_id):
                return False, "Dates overlap with another booking for this car!"

            booking_record["Pickup Date"] = pickup_date_str
            booking_record["Return Date"] = return_date_str
            booking_record["Days"] = days
            booking_record["Total Price"] = booking_record["Price Per Day"] * days
            self.save_booking()
            return True, f"Booking {booking_id} updated successfully!"
        except ValueError:
            return False, "Invalid date format."

    def cancel_booking(self, booking_id):
        user_bookings = [b for b in self.booking if b.get("Username") == self.current_user.username]
        booking_record = next((b for b in user_bookings if b.get("Booking ID") == booking_id), None)
        
        if not booking_record:
            return False, "Booking ID not found or unauthorized access."

        car_id = booking_record["Car ID"]
        self.booking.remove(booking_record)
        
        remaining = [b for b in self.booking if b["Car ID"] == car_id]
        if not remaining:
            car = self._find_car(car_id)
            if car:
                car.available = "Available"
            self.save_cars()

        self.save_booking()
        return True, f"Booking {booking_id} cancelled successfully."

    def checkout(self, name, phone, payment):
        user_bookings = [b for b in self.booking if b.get("Username") == self.current_user.username]
        if not user_bookings:
            return False, "No active bookings to checkout!"

        subtotal, discounted_total, discount_rate, total_with_gst, gst_amount, fuel_charges, insurance_charges, final_grand_total = self.compute_totals(user_bookings)
        receipt_no = self.get_next_receipt_number()
        
        lines = []
        lines.append("=" * 85)
        lines.append("{:^85}".format("CAR RENTAL - RECEIPT"))
        lines.append("=" * 85)
        lines.append(f"Receipt No        : {receipt_no}")
        lines.append(f"Customer Name     : {name}")
        lines.append(f"Username          : {self.current_user.username}")
        lines.append(f"Phone             : {phone if phone else 'N/A'}")
        lines.append(f"Date & Time       : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        lines.append(f"Payment Method    : {payment}")
        lines.append("-" * 85)
        lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format("ID", "Car Model", "Days", "Price", "Subtotal"))
        lines.append("-" * 85)
    
        for item in user_bookings:
            sub = item["Price Per Day"] * item["Days"]
            lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format(
                item["Car ID"], item["Car Model"][:20], item["Days"],
                self.format_currency(item["Price Per Day"]), self.format_currency(sub)
            ))
    
        lines.append("-" * 85)
        lines.append("{:>68} {:>15}".format("Subtotal:", self.format_currency(subtotal)))
        if discount_rate > 0:
            lines.append("{:>68} -{:>14}".format(f"Discount ({int(discount_rate*100)}%):", self.format_currency(subtotal - discounted_total)))
        lines.append("{:>68} {:>15}".format("After Discount:", self.format_currency(discounted_total)))
        lines.append("{:>68} +{:>14}".format("GST (5%):", self.format_currency(gst_amount)))
        lines.append("{:>68} +{:>14}".format("Fuel Charges:", self.format_currency(fuel_charges)))
        lines.append("{:>68} +{:>14}".format("Insurance:", self.format_currency(insurance_charges)))
        lines.append("=" * 85)
        lines.append("{:>68} {:>15}".format("GRAND TOTAL:", self.format_currency(final_grand_total)))
        lines.append("=" * 85)
        bill_text = "\n".join(lines)

        receipt_file = os.path.join(self.receipt_dir, f"receipt_{receipt_no}.txt")
        with open(receipt_file, "w", encoding="utf-8") as f:
            f.write(bill_text)

        self.booking_history.append({
            "Receipt No": receipt_no, 
            "Customer Name": name, 
            "Username": self.current_user.username,
            "Phone": phone,
            "Date": datetime.now().strftime("%Y-%m-%d"), 
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Payment Method": payment,
            "Grand Total": final_grand_total,
            "Items": user_bookings
        })
        self.save_booking_history()
        return True, bill_text, receipt_file