# Car Rental System

A console-based Car Rental System built with Python using Object-Oriented Programming (OOP) principles. This project demonstrates JSON file handling, vehicle status management, automated receipt generation, discount & tax calculations, admin management, and menu-driven programming.

---

## Features

* **Admin Panel:**
  * Secure Admin Login
  * View Cars Fleet
  * Add New Car
  * Update Car Details
  * Remove Car
  * View Booking History
  * View Sales Report (Total Revenue & Total Bookings)

* **Customer System:**
  * View Cars Fleet
  * Search Car
    * By Car ID
    * By Car Category
    * By Car Brand
  * Rent Car (with Pickup/Return date validation — no past dates allowed)
  * View Current Booking
  * Update Booking
    * Change Dates
    * Change Vehicle
  * Cancel Booking
  * Calculate Bill (Subtotal, Discount, GST, Fuel & Insurance breakdown)
  * Checkout (generates itemized receipt and payment method selection)
  * Return Car (marks vehicle Available again)

* **Data & System Features:**
  * Persistent JSON Storage for Cars, Active Booking, and Booking History
  * Auto-generated Sequential Receipt Numbers (`receipt_1001.txt`)
  * Tiered Discounts (5% above Rs. 15,000, 10% above Rs. 25,000)
  * GST (5%), Fuel Charges (5%), Insurance Charges (2%)
  * Input Validation and Exception Handling (including corrupt JSON recovery)

---

## Technologies Used

* **Python 3** (Object-Oriented Programming)
* **JSON Module** (Data persistence)
* **Datetime Module** (Date validation and timestamp tracking)
* **OS Module** (Directory management and file IO)
* **Sys Module** (System utilities)

---

## Project Structure

```text
Car-Rental-System/
│
├── car_rental_system.py
├── cars.json
├── customer_receipts/
│   ├── receipt_1001.txt
│   └── ...
├── .gitignore
└── README.md
```

---

## How to Run

Clone the repository

```bash
git clone https://github.com/osaid400/Car-Rental-System.git
```

Move into the project folder

```bash
cd Car-Rental-System
```

Run the project

```bash
python car_rental_system.py
```

---

## Example Outputs

### View Cars Fleet

```text
====================================================================================================
Car ID     Brand        Model            Category             Status          Price Per Day
====================================================================================================
101        Toyota       Corolla          Sedan                Available       Rs. 5,000.00
102        Honda        Civic            Sedan                Available       Rs. 5,500.00
103        Suzuki       Alto             Hatchback            Available       Rs. 2,500.00
====================================================================================================
```

### Search Car

```text
Search by:
1. Car ID
2. Car Category
3. Car Brand
Enter your choice: 2

Enter the Car Category to search: suv

====================================================================================================
Car ID     Brand        Model            Category             Status          Price Per Day
====================================================================================================
108        KIA          Sportage         SUV                  Available       Rs. 9,000.00
109        Hyundai      Tucson           SUV                  Available       Rs. 9,500.00
====================================================================================================
```

### Rent Car

```text
Enter the Car ID to book: 102

====================================================================================================
Car ID     Brand        Model            Category             Status          Price Per Day
====================================================================================================
102        Honda        Civic            Sedan                Available       Rs. 5,500.00
====================================================================================================

Enter Pickup Date (DD-MM-YYYY): 18-07-2026
Enter Return Date (DD-MM-YYYY): 21-07-2026

(Booking summary is printed automatically after successful booking)
```

### View Current Booking

```text
======================================================================================================================
Car ID          Car Model               Car Category                    Price Per Day        Days      Subtotal
======================================================================================================================
102             Civic                   Sedan                              Rs. 5,500.00           3      Rs. 16,500.00
======================================================================================================================
                                                                                     Subtotal:      Rs. 16,500.00
                                                                                     GST (5%):     +Rs. 825.00
                                                                              Fuel Charges (5%):    +Rs. 825.00
                                                                                Insurance (2%):     +Rs. 330.00
======================================================================================================================
                                                                                  GRAND TOTAL:      Rs. 18,480.00
======================================================================================================================
```

### Update Booking

```text
====================================================================================================================
Car ID     Car Model            Car Category         Price Per Day        Pickup Date        Return Date        Days
====================================================================================================================
102        Civic                Sedan                Rs. 5,500.00         18-07-2026         21-07-2026            3
====================================================================================================================
Total: Rs. 16,500.00
====================================================================================================================

What would you like to update?
1. Dates
2. Change Car
3. Cancel

Enter your choice (1-3): 1
Enter new Pickup Date (DD-MM-YYYY): 18-07-2026
Enter new Return Date (DD-MM-YYYY): 23-07-2026

Booking dates updated for Car 102. New days: 5.
```

### Cancel Booking

```text
Enter the Car ID to cancel booking: 102

--------------------------------------------- Cancel Booking - Confirm --------------------------------------------
Car ID     Model            Category         Price/Day        Pickup Date    Return Date    Days          Total
====================================================================================================================
102        Civic            Sedan            Rs. 5,500.00     18-07-2026     23-07-2026        5      Rs. 27,500.00
====================================================================================================================
Are you sure you want to cancel this booking? (y/n): y

----------------------------------------------- Booking cancelled -----------------------------------------------
```

### Checkout (Payment & Receipt Generation)

```text
Enter customer name (leave blank for 'Guest'): Osaid
Enter customer phone (optional): 03001234567

==================== PAYMENT METHOD ====================
1. Cash
2. Card
3. Mobile Payment
Enter your choice (1, 2, or 3): 2

Proceed to checkout for Osaid? (y/n): y

Receipt saved to customer_receipts/receipt_1001.txt
Thank you for Renting Cars with us!
```

### Receipt Example (.txt output)

```text
=====================================================================================
                              CAR RENTAL - RECEIPT
=====================================================================================
Receipt No        : 1001
Customer Name     : Osaid
Phone             : 03001234567
Date & Time       : 18-07-2026 11:45:00
Payment Method    : Card
-------------------------------------------------------------------------------------
ID       Car Model              Days               Price           Subtotal
-------------------------------------------------------------------------------------
102      Civic                    5             Rs. 5,500.00       Rs. 27,500.00
-------------------------------------------------------------------------------------
                                                           Subtotal:    Rs. 27,500.00
                                                     After Discount:    Rs. 26,125.00
                                                           GST (5%): +   Rs. 1,306.25
                                                       Fuel Charges: +   Rs. 1,306.25
                                                  Insurance Charges: +     Rs. 522.50
=====================================================================================
                                                     PAYMENT METHOD:            Card
                                                        GRAND TOTAL:   Rs. 29,260.00
=====================================================================================
```

---

## Concepts Covered

* **Object-Oriented Programming (OOP):** Class design and encapsulation (`Car`, `User`, `CarRentalManager`), with `to_dict()` / `from_dict()` serialization.
* **CRUD Operations:** Complete management of car fleet and customer bookings.
* **JSON Data Serialization:** Managing persistent state across multiple files (`cars.json`, `car_booking.json`, `car_booking_history.json`), with corrupt-file recovery.
* **Financial Logic:** Tiered discounts, GST, fuel charges, and insurance calculations via a shared `compute_totals()` method.
* **Date Handling:** Pickup/return date validation using the `datetime` module (rejecting past dates and invalid ranges).
* **Defensive Input Handling:** Input validation (no negative prices, valid IDs) and exception handling across all CLI menus.
* **Menu-Driven Programming:** Separate Admin and Customer menu flows with role-based access.

---

## Future Improvements

* Customer Authentication (currently any user can cancel/update a booking by Car ID alone)
* Unique Booking IDs (currently a car can only have one active booking at a time)
* Date-Range Overlap Checking for multi-period bookings
* SQLite Database Migration
* GUI Version (Tkinter) / Web API (Flask/FastAPI)
* Regex-based Phone/Customer ID Validation
* Discount & Promo Coupon Codes

---

## Learning Outcomes

This project helped me practice and solidify key software engineering concepts:

* **Object-Oriented Programming (OOP):** Structured the application into clean, reusable components (`Car`, `User`, `CarRentalManager`).
* **Persistent Data Management:** Learned to serialize and deserialize data across multiple JSON state files, and handle corrupted files gracefully.
* **Financial Calculations:** Built accurate multi-step billing logic (subtotal → discount → GST → fuel → insurance) shared across both preview and checkout flows to avoid code duplication.
* **Date Validation:** Implemented real-world date logic to prevent invalid or past-dated bookings.
* **Defensive Programming:** Applied `try-except` handling to protect against invalid input and corrupt data files.
* **Debugging Practice:** Identified and fixed a real regression bug introduced during refactoring (an undefined variable reference), reinforcing the importance of testing every code path after a refactor.

---

## Author

**Muhammad Abdullah Farooq**

GitHub: [https://github.com/osaid400](https://github.com/osaid400)