# ============================================
# MODULE: UI (User Interface & CLI Menus)
# ============================================

from src.manager import CarRentalManager


class CarRentalUI:
    def __init__(self):
        self.system = CarRentalManager()

    def main_menu(self):
        while True:
            print("\n============================= MAIN MENU ==============================")
            print("1. Customer Portal")
            print("2. Admin Portal")
            print("0. Exit System")
            print("======================================================================")

            choice = input("Enter your choice (0-2): ").strip()

            if choice == "1":
                self.customer_portal()
            elif choice == "2":
                self.admin_portal()
            elif choice == "0":
                print("Thank you for using Car Rental System. Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")

    def customer_portal(self):
        while True:
            print("\n================== CUSTOMER PORTAL ==================")
            print("1. Login")
            print("2. Sign Up")
            print("0. Back to Main Menu")
            print("=====================================================")
            sub_choice = input("Enter choice: ").strip()
            if sub_choice == "1":
                username = input("Enter username: ").strip()
                password = input("Enter password: ").strip()
                if self.system.customer_login(username, password):
                    print(f"Welcome back, {username}!")
                    self.customer_menu()
                    break
                else:
                    print("Invalid username or password!")
            elif sub_choice == "2":
                print("\n==================== CUSTOMER SIGN UP ====================")
                username = input("Choose username: ").strip()
                password = input("Choose password: ").strip()
                success, msg = self.system.register_customer(username, password)
                print(msg)
            elif sub_choice == "0":
                break
            else:
                print("Invalid choice!")

    def admin_portal(self):
        print("\n===================== ADMIN LOGIN ======================")
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()
        if self.system.admin_login(username, password):
            print("Admin login successful!")
            self.admin_menu()
        else:
            print("Invalid credentials! Access denied.")

    def admin_menu(self):
        while True:
            print("\n===================== ADMIN PANEL ======================")
            print("1. View Cars")
            print("2. Add New Car")
            print("3. Update Car Details")
            print("4. Remove Car")
            print("5. View Booking History")
            print("6. View Advanced Sales Report")
            print("0. Logout")
            print("=========================================================")

            try:
                choice = int(input("Enter option number: "))
            except ValueError:
                print("Invalid Choice! Please enter a number.")
                continue

            if choice == 1:
                self.view_cars()
            elif choice == 2:
                self.add_new_car()
            elif choice == 3:
                self.update_car_details()
            elif choice == 4:
                self.remove_car()
            elif choice == 5:
                self.view_booking_history()
            elif choice == 6:
                self.view_sales()
            elif choice == 0:
                print("Logging out from Admin Panel...")
                return
            else:
                print("Invalid choice! Please try again.")

    def customer_menu(self):
        while True:
            print(f"\n=================== CUSTOMER MENU ({self.system.current_user.username}) ===================")
            print("1. View Cars")
            print("2. Search Car")
            print("3. Rent Car")
            print("4. View My Booking")
            print("5. Update Booking")
            print("6. Cancel Booking")
            print("7. Calculate Bill")
            print("8. Advanced Payment Checkout")
            print("9. Return Car")
            print("0. Logout")
            print("=========================================================================")
            
            try: 
                choice = int(input("Enter the Number: "))
            except ValueError:
                print("Invalid! Choose between 0 - 9")
                continue

            if choice == 1:
                self.view_cars()
            elif choice == 2: 
                self.search_car()
            elif choice == 3: 
                self.rent_car()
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
                self.system.current_user = None
                return
            else:
                print("Invalid!")

    def view_cars(self):
        if not self.system.cars:
            print("No cars available!")
            return
        print("="*105)
        print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<15}".format("Car ID", "Brand", "Model", "Category", "Status", "Price Per Day"))
        print("="*105)
        for car in self.system.cars:
            print("{:<10} {:<12} {:<16} {:<20} {:<15} {:<15}".format(
                car.car_id, car.brand, car.model, car.category, car.available, self.system.format_currency(car.price_per_day)
            ))
        print("="*105)

    def search_car(self):
        while True:
            print("Search by:\n1. Car ID\n2. Car Category\n3. Car Brand\n0. Back")
            search_choice = input("Enter your choice: ").strip()

            if search_choice == "1":
                try:
                    search_id = int(input("Enter the Car ID: ").strip())
                except ValueError:
                    print("Invalid Car ID!")
                    continue
                car = self.system._find_car(search_id)
                if not car:
                    print("No Cars found.")
                    continue
                self.view_cars_table([car])
            elif search_choice == "2":
                cat = input("Enter Category: ").strip()
                res = [c for c in self.system.cars if cat.lower() in c.category.lower()]
                self.view_cars_table(res)
            elif search_choice == "3":
                brand = input("Enter Brand: ").strip()
                res = [c for c in self.system.cars if brand.lower() in c.brand.lower()]
                self.view_cars_table(res)
            elif search_choice == "0":
                break
            else:
                print("Invalid choice!")

    def view_cars_table(self, cars_list):
        if not cars_list:
            print("No cars found.")
            return
        print("="*105)
        print("{:<10} {:<12} {:<16} {:<20} {:<17} {:<15}".format("Car ID", "Brand", "Model", "Category", "Status", "Price Per Day"))
        print("="*105)
        for car in cars_list:
            print("{:<10} {:<12} {:<16} {:<20} {:<15} {:<15}".format(
                car.car_id, car.brand, car.model, car.category, car.available, self.system.format_currency(car.price_per_day)
            ))
        print("="*105)

    def rent_car(self):
        try:
            car_id = int(input("Enter the Car ID to book: ").strip())
        except ValueError:
            print("Invalid Car ID!")
            return

        pickup_date_str = input("Enter Pickup Date (DD-MM-YYYY): ").strip()
        return_date_str = input("Enter Return Date (DD-MM-YYYY): ").strip()

        success, result = self.system.rent_car(car_id, pickup_date_str, return_date_str)
        if success:
            print(f"✅ Car successfully booked! Your Booking ID is {result}")
            booking_record = next(b for b in self.system.booking if b["Booking ID"] == result)
            self.system.print_booking_summary([booking_record])
        else:
            print(f"❌ {result}")

    def view_my_booking(self):
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username]
        if not user_bookings:
            print("You have no active bookings!")
            return
        print("\n=============================================== MY BOOKINGS ===============================================")
        self.system.print_booking_summary(user_bookings)

    def update_booking(self):
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username]
        if not user_bookings:
            print("No active bookings to update.")
            return

        print("\nYour Active Bookings:")
        self.system.print_booking_summary(user_bookings)

        booking_id = input("Enter Booking ID to update: ").strip().upper()
        pickup_date_str = input("Enter new Pickup Date (DD-MM-YYYY): ").strip()
        return_date_str = input("Enter new Return Date (DD-MM-YYYY): ").strip()

        success, msg = self.system.update_booking(booking_id, pickup_date_str, return_date_str)
        print(msg if success else f"❌ {msg}")

    def cancel_booking(self):
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username]
        if not user_bookings:
            print("No active bookings to cancel.")
            return

        print("\nYour Active Bookings:")
        self.system.print_booking_summary(user_bookings)

        booking_id = input("Enter Booking ID to cancel: ").strip().upper()
        confirm = input(f"Are you sure you want to cancel booking {booking_id}? (y/n): ").strip().lower()
        if confirm == 'y':
            success, msg = self.system.cancel_booking(booking_id)
            print(msg)

    def calculate_bill(self):
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username] # handled correctly in manager
        # Let's call system method or replicate table
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username]
        if not user_bookings:
            print("No active bookings found!")
            return
        print("\n=============================================== BILL DETAILS ===============================================")
        self.system.print_booking_summary(user_bookings)

    def checkout(self):
        user_bookings = [b for b in self.system.booking if b.get("Username") == self.system.current_user.username]
        if not user_bookings:
            print("No active bookings to checkout!")
            return

        name = input("Enter customer full name: ").strip() or self.system.current_user.username
        phone = input("Enter phone number: ").strip()
        
        print("\n==================== PAYMENT METHOD ====================")
        print("1. Cash\n2. Card\n3. Mobile Payment")
        choice = input("Enter choice (1-3): ").strip()
        payment = "Card" if choice == "2" else ("Mobile Payment" if choice == "3" else "Cash")

        confirm = input("Proceed to checkout? (y/n): ").lower()
        if confirm != 'y': 
            print("Checkout cancelled.")
            return

        success, bill_text, receipt_file = self.system.checkout(name, phone, payment)
        if success:
            print("\n" + bill_text)
            print(f"\nReceipt saved to: {receipt_file}")

    def return_car(self):
        print("\n===================== RETURN CAR =====================")
        booking_id = input("Enter Booking ID to return: ").strip().upper()
        success, msg = self.system.return_car(booking_id)
        print(msg)

    def add_new_car(self):
        try:
            car_id = int(input("Enter Car ID: "))
            brand = input("Enter Brand: ").strip()
            model = input("Enter Model: ").strip()
            category = input("Enter Category: ").strip()
            price = float(input("Enter Price per Day: "))
            success, msg = self.system.add_new_car(car_id, brand, model, category, price)
            print(msg)
        except ValueError:
            print("Invalid input!")

    def update_car_details(self):
        try:
            car_id = int(input("Enter Car ID to update: "))
            car = self.system._find_car(car_id)
            if not car:
                print("Car not found!")
                return
            brand = input(f"Enter Brand ({car.brand}): ").strip()
            model = input(f"Enter Model ({car.model}): ").strip()
            category = input(f"Enter Category ({car.category}): ").strip()
            price_input = input(f"Enter Price per Day ({car.price_per_day}): ").strip()
            price = float(price_input) if price_input else None
            success, msg = self.system.update_car_details(car_id, brand, model, category, price)
            print(msg)
        except ValueError:
            print("Invalid input!")

    def remove_car(self):
        try:
            car_id = int(input("Enter car ID to remove: "))
            success, msg = self.system.remove_car(car_id)
            print(msg)
        except ValueError:
            print("Invalid car ID!")

    def view_booking_history(self):
        self.system.view_booking_history()

    def view_sales(self):
        self.system.view_sales()