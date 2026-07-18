# Car Rental System
# Author: Muhammad Abdullah Farooq
# Language: Python
# Level: Beginner

import sys
import json
import os
from datetime import datetime

# Files configurations

CARS_FILE = "cars.json"
BOOKING_FILE = "car_booking.json"
HISTORY_FILE = "car_booking_history.json"
RECEIPTS_DIR = "car_receipts"

# Ensure receipts directory exists

if not os.path.exists(RECEIPTS_DIR):
    os.makedirs(RECEIPTS_DIR)

print("============ Welcome to Car Rental System =============")

# Initial hardcoded data if file doesn't exist

default_cars = [
    {"Car ID":101,"Brand":"Toyota","Model":"Corolla","Category":"Sedan","Price Per Day":5000,"Status":"Available"},
    {"Car ID":102,"Brand":"Honda","Model":"Civic","Category":"Sedan","Price Per Day":5500,"Status":"Available"},
    {"Car ID":103,"Brand":"Suzuki","Model":"Alto","Category":"Hatchback","Price Per Day":2500,"Status":"Available"},
    {"Car ID":104,"Brand":"Suzuki","Model":"Swift","Category":"Hatchback","Price Per Day":3500,"Status":"Available"},
    {"Car ID":105,"Brand":"Toyota","Model":"Yaris","Category":"Sedan","Price Per Day":4800,"Status":"Available"},
    {"Car ID":106,"Brand":"Honda","Model":"City","Category":"Sedan","Price Per Day":5200,"Status":"Available"},
    {"Car ID":107,"Brand":"Hyundai","Model":"Elantra","Category":"Sedan","Price Per Day":6000,"Status":"Available"},
    {"Car ID":108,"Brand":"KIA","Model":"Sportage","Category":"SUV","Price Per Day":9000,"Status":"Available"},
    {"Car ID":109,"Brand":"Hyundai","Model":"Tucson","Category":"SUV","Price Per Day":9500,"Status":"Available"},
    {"Car ID":110,"Brand":"Toyota","Model":"Fortuner","Category":"SUV","Price Per Day":15000,"Status":"Available"},
    {"Car ID":111,"Brand":"Toyota","Model":"Hilux","Category":"Pickup","Price Per Day":14000,"Status":"Available"},
    {"Car ID":112,"Brand":"Isuzu","Model":"D-Max","Category":"Pickup","Price Per Day":13500,"Status":"Available"},
    {"Car ID":113,"Brand":"MG","Model":"HS","Category":"SUV","Price Per Day":10000,"Status":"Available"},
    {"Car ID":114,"Brand":"KIA","Model":"Picanto","Category":"Hatchback","Price Per Day":3200,"Status":"Available"},
    {"Car ID":115,"Brand":"Suzuki","Model":"Wagon R","Category":"Hatchback","Price Per Day":2800,"Status":"Available"},
    {"Car ID":116,"Brand":"Honda","Model":"BR-V","Category":"SUV","Price Per Day":8500,"Status":"Available"},
    {"Car ID":117,"Brand":"Toyota","Model":"Camry","Category":"Luxury","Price Per Day":12000,"Status":"Available"},
    {"Car ID":118,"Brand":"BMW","Model":"320i","Category":"Luxury","Price Per Day":25000,"Status":"Available"},
    {"Car ID":119,"Brand":"Mercedes","Model":"C200","Category":"Luxury","Price Per Day":28000,"Status":"Available"},
    {"Car ID":120,"Brand":"Audi","Model":"A4","Category":"Luxury","Price Per Day":27000,"Status":"Available"},
    {"Car ID":121,"Brand":"Toyota","Model":"Land Cruiser","Category":"SUV","Price Per Day":30000,"Status":"Available"},
    {"Car ID":122,"Brand":"Hyundai","Model":"Sonata","Category":"Sedan","Price Per Day":7000,"Status":"Available"},
    {"Car ID":123,"Brand":"Nissan","Model":"Dayz","Category":"Hatchback","Price Per Day":2600,"Status":"Available"},
    {"Car ID":124,"Brand":"Changan","Model":"Alsvin","Category":"Sedan","Price Per Day":4500,"Status":"Available"},
    {"Car ID":125,"Brand":"DFSK","Model":"Glory 580","Category":"SUV","Price Per Day":8800,"Status":"Available"}
]

# JSON Data Persistence Handlers
def load_data():
    global cars, booking
    # Load Cars
    if os.path.exists(CARS_FILE):
        with open(CARS_FILE, "r") as f:
            cars = json.load(f)
    else:
        cars = default_cars
        save_cars()
        
    # Load Active Bookings
    if os.path.exists(BOOKING_FILE):
        with open(BOOKING_FILE, "r") as f:
            booking = json.load(f)
    else:
        booking = []

def save_cars():
    with open(CARS_FILE, "w") as f:
        json.dump(cars, f, indent=6)

def save_booking():
    with open(BOOKING_FILE, "w") as f:
        json.dump(booking, f, indent=6)

def get_next_receipt_number():
    if not os.path.exists(HISTORY_FILE):
        return 1001
    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
            if history:
                return history[-1].get("Receipt No", 1000) + 1
    except Exception:
        pass
    return 1001

def save_to_history(records):
    history = []
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                history = json.load(f)
        except Exception:
            pass
    history.extend(records)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=6)

def format_currency(amount):
    return f"Rs. {amount}"

def view_cars():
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
            format_currency(car.get("Price Per Day", 0))
        ))
    print("="*100)

def search_car():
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
                format_currency(car.get("Price Per Day", 0))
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
                    format_currency(car.get("Price Per Day", 0))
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
                    format_currency(car.get("Price Per Day", 0))
                ))
            print("="*100)
            return

def rent_car():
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
            format_currency(car.get("Price Per Day", 0))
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

    booking.append(booking_record)
    car["Status"] = "Booked"
    
    save_cars()
    save_booking()

    print()
    print("------------------------------------------------ Booking Details -----------------------------------------------")
    print("=" * 120)
    print("{:<10} {:<12} {:<25} {:<22} {:<17} {:<14} {:>6}".format(
        "Car ID", "Car Model", "Car Category", "Price Per Day", "Pickup Date", "Return Date", "Days"))
    print("=" * 120)
    print("{:<10} {:<12} {:<25} {:<22} {:<17} {:<14} {:>6}".format(
        booking_record.get("Car ID", ""),
        booking_record.get("Car Model", ""),
        booking_record.get("Car Category", ""),
        format_currency(booking_record.get("Price Per Day", 0)),
        booking_record.get("Pickup Date", ""),
        booking_record.get("Return Date", ""),
        booking_record.get("Days", 0)
    ))
    print("-" * 120)
    print("{:>65}".format("Total: " + format_currency(booking_record.get("Total Price", 0))))
    print("{:>30}".format(f"Car {car_id} booked successfully for {days} Day(s)."))
    print("=" * 120)

def view_my_booking():
    if not booking:
        print("="*120)
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("="*120)
        return

    print()
    print("=" * 120)
    print("------------------------------------------------ Booking Details -----------------------------------------------")
    print("=" * 120)
    print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
        "Car ID", "Model", "Category", "Price/Day", "Pickup Date", "Return Date", "Days", "Total"))
    print("="*120)

    grand_total = 0
    for rec in booking:
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            rec.get("Car ID", ""),
            rec.get("Car Model", ""),
            rec.get("Car Category", ""),
            format_currency(rec.get("Price Per Day", 0)),
            rec.get("Pickup Date", ""),
            rec.get("Return Date", ""),
            rec.get("Days", 0),
            format_currency(rec.get("Total Price", 0))
        ))
        grand_total += rec.get("Total Price", 0)

    print("-" * 120)
    print("{:<86} {:>14}".format("Grand Total:", format_currency(grand_total)))
    print("=" * 120)
    print()
    return

def update_booking():
    global booking, cars

    if not booking:
        print("="*120)
        print("------------------------------------------ Booking is Empty! Nothing to Update------------------------------------------")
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
        format_currency(rec.get("Price Per Day", 0)),
        rec.get("Pickup Date", ""),
        rec.get("Return Date", ""),
        rec.get("Days", 0)
    ))
    print("-" * 120)
    print("{:>65}".format("Total: " + format_currency(rec.get("Total Price", 0))))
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
                format_currency(c.get("Price Per Day", 0))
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
    save_cars()
    save_booking()

def cancel_booking():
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
        format_currency(rec.get("Price Per Day", 0)),
        rec.get("Pickup Date", ""),
        rec.get("Return Date", ""),
        rec.get("Days", 0),
        format_currency(rec.get("Total Price", 0))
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

    save_cars()
    save_booking()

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
        format_currency(record.get("Price Per Day", 0)),
        record.get("Pickup Date", ""),
        record.get("Return Date", ""),
        record.get("Days", 0),
        format_currency(record.get("Total Price", 0))
    ))

    print("-" * 120)
    print("{:>65}".format("Refund/Total freed: " + format_currency(record.get("Total Price", 0))))
    print("{:>30}".format(f"Car {car_id} booking cancelled successfully."))
    print("=" * 120)
    print()

def calculate_bill():
    if not booking:
        print("="*120)
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("="*120)
        return 0

    try:
        inp = input("Enter Car ID to calculate bill for (or press Enter for all): ").strip()
    except Exception:
        inp = ""

    if inp != "":
        try:
            car_id = int(inp)
        except ValueError:
            print("Invalid Car ID input.")
            return 0

        record = next((r for r in booking if r["Car ID"] == car_id), None)
        if not record:
            print("No booking found for that Car ID.")
            return 0

        print()
        print("=" * 120)
        print("------------------------------------------------ Bill Details -----------------------------------------------")
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            "Car ID", "Model", "Category", "Price/Day", "Pickup Date", "Return Date", "Days", "Total"))
        print("=" * 120)
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            record.get("Car ID", ""),
            record.get("Car Model", ""),
            record.get("Car Category", ""),
            format_currency(record.get("Price Per Day", 0)),
            record.get("Pickup Date", ""),
            record.get("Return Date", ""),
            record.get("Days", 0),
            format_currency(record.get("Total Price", 0))
            ))
        print("-" * 120)
        print("{:>65}".format("Total: " + format_currency(record.get("Total Price", 0))))
        print("=" * 120)
        return record.get("Total Price", 0)

    print()
    print("=" * 120)
    print("------------------------------------------------ Bill Details (All Bookings) -----------------------------------------------")
    print("=" * 120)
    print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
        "Car ID", "Model", "Category", "Price/Day", "Pickup Date", "Return Date", "Days", "Total"))
    print("=" * 120)

    total_amount = 0
    for record in booking:
        print("{:<10} {:<16} {:<16} {:<16} {:<14} {:<14} {:>6} {:>14}".format(
            record.get("Car ID", ""),
            record.get("Car Model", ""),
            record.get("Car Category", ""),
            format_currency(record.get("Price Per Day", 0)),
            record.get("Pickup Date", ""),
            record.get("Return Date", ""),
            record.get("Days", 0),
            format_currency(record.get("Total Price", 0))
            ))
        total_amount += record.get("Total Price", 0)

    print("-" * 120)
    print("{:>65}".format("Grand Total: " + format_currency(total_amount)))
    print("=" * 120)
    return total_amount

def return_car():
    global booking, cars

    if not booking:
        print("="*120)
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("="*120)
        return

    inp = input("Enter Car ID to return car (or press Enter to return all cars): ").strip()

    # Get customer metadata for professional receipt execution
    cust_name = input("Enter customer name (leave blank for 'Guest'): ").strip()
    if not cust_name:
        cust_name = "Guest"
    cust_phone = input("Enter customer phone (optional): ").strip()
    if not cust_phone:
        cust_phone = "N/A"

    checkout_items = []
    
    # ---------------- Single Car return ----------------
    if inp != "":
        try:
            car_id = int(inp)
        except ValueError:
            print("Invalid Car ID input.")
            return

        booking_index = next((i for i, r in enumerate(booking) if r["Car ID"] == car_id), None)
        if booking_index is None:
            print("No booking found for that Car ID.")
            return

        record = booking.pop(booking_index)
        checkout_items.append(record)

        car = next((c for c in cars if c["Car ID"] == car_id), None)
        if car:
            car["Status"] = "Available"

    # ---------------- Return all ----------------
    else:
        while booking:
            record = booking.pop(0)
            checkout_items.append(record)
            car = next((c for c in cars if c["Car ID"] == record["Car ID"]), None)
            if car:
                car["Status"] = "Available"

    # Save structural logs state
    save_cars()
    save_booking()

    # Build and dynamic parse structural invoice receipts
    receipt_no = get_next_receipt_number()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    grand_total = sum(item["Total Price"] for item in checkout_items)

    # Generate layout standard template string mapping data
    receipt_str = "=" * 60 + "\n"
    receipt_str += f"{'Car Rental System - RECEIPT':^60}\n"
    receipt_str += "=" * 60 + "\n\n"
    receipt_str += f"Receipt No    : {receipt_no}\n"
    receipt_str += f"Customer Name : {cust_name}\n"
    receipt_str += f"Phone         : {cust_phone}\n"
    receipt_str += f"Date & Time   : {current_time}\n\n"
    receipt_str += "-" * 60 + "\n"
    receipt_str += "{:<10} {:<12} {:<12} {:>8} {:>14}\n".format("Car ID", "Model", "Price/Day", "Days", "Subtotal")
    receipt_str += "-" * 60 + "\n"

    for item in checkout_items:
        receipt_str += "{:<10} {:<12} {:<12} {:>8} {:>14}\n".format(
            item["Car ID"],
            item["Car Model"],
            f"Rs. {item['Price Per Day']}",
            item["Days"],
            f"Rs. {item['Total Price']}"
        )
        receipt_str += f"   Dates: {item['Pickup Date']} to {item['Return Date']}\n"

    receipt_str += "-" * 60 + "\n"
    receipt_str += f"{'Grand Total:':>40} Rs. {grand_total:>12}\n"
    receipt_str += "=" * 60 + "\n"

    # Print structural output to terminal console interface
    print(receipt_str)

    # Persistent log system record mapping history
    history_records = []
    for item in checkout_items:
        hist_entry = item.copy()
        hist_entry["Receipt No"] = receipt_no
        hist_entry["Customer Name"] = cust_name
        hist_entry["Phone"] = cust_phone
        hist_entry["Checkout Time"] = current_time
        history_records.append(hist_entry)
    save_to_history(history_records)

    # Write explicit structural bill asset files directly
    receipt_filename = f"{RECEIPTS_DIR}/receipt_{receipt_no}.txt"
    with open(receipt_filename, "w") as f:
        f.write(receipt_str)
        
    print(f"Receipt successfully saved to {receipt_filename}")

def exit_system():
    print("Thank you for Rent Cars from Us!")
    print("Good Bye! Have a nice day!")
    print("Exiting the Car Rental System...")
    input("Press Enter to close window!")
    sys.exit()

# System initial entry data loaders execution mapping
load_data()

while True:
    print()
    print("=============== Select the Option (0-8) ===============")
    print("1. View Cars")
    print("2. Search Car")
    print("3. Rent Car")
    print("4. View My Booking")
    print("5. Update Booking ")
    print("6. Cancel Booking")
    print("7. Calculate Bill")
    print("8. Return Car")
    print("0. Exit")
    print("========================================================")

    try:
        choice = int(input("Enter the number: "))
    except ValueError:
        print("Invalid Choice! Please enter a number.")
        continue
    except Exception as e:
        print(f"An error occurred: {e}")
        continue
    print()
    
    if choice == 1:
        view_cars()
    elif choice == 2:
        search_car()
    elif choice == 3:
        rent_car()
    elif choice == 4:
        view_my_booking()
    elif choice == 5:
        update_booking()
    elif choice == 6:
        cancel_booking()
    elif choice == 7:
        calculate_bill()
    elif choice == 8:
        return_car()
    elif choice == 0:
        exit_system()
    else:
        print("Invalid choice! Please try again.")