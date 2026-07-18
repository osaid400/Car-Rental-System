
# Car Rental System

A console-based Car Rental System built with Python. This project demonstrates JSON file handling, vehicle status management, text receipt generation, booking history preservation, and menu-driven programming.

---

## Features

* View Cars Fleet
* Search Car
  * By Car ID
  * By Car Category
  * By Car Brand
* Rent Car
* View Current Booking
* Update Booking
  * Change Dates
  * Change Vehicle
* Cancel Booking
* Calculate Bill
* Return Car (Checkout System)
* Automatic Receipt Number Generation
* Save Customer Receipts (.txt)
* Booking History (JSON)
* Cars Database Persistence (JSON)
* Current Booking Persistence (JSON)
* Vehicle Status Management
* Input Validation
* Exception Handling

---

## Technologies Used

* Python 3
* JSON
* Datetime Module
* OS Module

---

## Project Structure

```text
Car-Rental-System/
│
├── car_rental.py
├── car_receipts/
│   ├── receipt_1001.txt
│   ├── receipt_1002.txt
│   └── ...
├── .gitignore
└── README.md

```

---

## How to Run

Clone the repository

```bash
git clone [https://github.com/osaid400/Car-Rental-System.git](https://github.com/osaid400/Car-Rental-System.git)

```

Move into the project folder

```bash
cd Car-Rental-System

```

Run the project

```bash
python car_rental.py

```

---

## Example Outputs

## View Menu

```text
====================================================================================================
Car ID     Brand        Model            Category             Status          Price Per Day
====================================================================================================
101        Toyota       Corolla          Sedan                Available       Rs. 5000    
102        Honda        Civic            Sedan                Available       Rs. 5500    
103        Suzuki       Alto             Hatchback            Available       Rs. 2500    

```

---

## Search Car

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
108        KIA          Sportage         SUV                  Available       Rs. 9000    
109        Hyundai      Tucson           SUV                  Available       Rs. 9500    

```

---

## Book Car

```text
Enter the Car ID to book: 102

Selected Car:
====================================================================================================
Car ID     Brand        Model            Category             Status          Price Per Day
====================================================================================================
102        Honda        Civic            Sedan                Available       Rs. 5500    
====================================================================================================

Enter Pickup Date (DD-MM-YYYY): 18-07-2026
Enter Return Date (DD-MM-YYYY): 21-07-2026

Car 102 booked successfully for 3 day(s).

```

---

## View Current Booking

```text
------------------------------------------------ Booking Details -----------------------------------------------

========================================================================================================================
Car ID     Model            Category         Price/Day        Pickup Date    Return Date    Days          Total
========================================================================================================================
102        Civic            Sedan            Rs. 5500         18-07-2026     21-07-2026        3      Rs. 16500
------------------------------------------------------------------------------------------------------------------------
Grand Total:                                                                                          Rs. 16500
========================================================================================================================

```

---

## Update Booking

```text
Current Booking Details:
========================================================================================================================
Car ID     Car Model        Car Category         Price Per Day        Pickup Date        Return Date        Days
========================================================================================================================
102        Civic            Sedan                Rs. 5500             18-07-2026         21-07-2026            3
------------------------------------------------------------------------------------------------------------------------

What would you like to update?
1. Dates
2. Change Car
3. Cancel

Enter your choice (1-3): 1
Enter new Pickup Date (DD-MM-YYYY): 18-07-2026
Enter new Return Date (DD-MM-YYYY): 23-07-2026

Booking dates updated for Car 102. New days: 5.

```

---

## Cancel Booking

```text
Enter the Car ID to cancel booking: 102

Car 102 booking cancelled successfully.

```

---

## Calculate Bill

```text
------------------------------------------------ Bill Details -----------------------------------------------

========================================================================================================================
Car ID     Model            Category         Price/Day        Pickup Date    Return Date    Days          Total
========================================================================================================================
102        Civic            Sedan            Rs. 5500         18-07-2026     23-07-2026        5      Rs. 27500
------------------------------------------------------------------------------------------------------------------------
Total: Rs. 27500
========================================================================================================================

```

---

## Return Car (Checkout)

```text
Enter Car ID to return car (or press Enter to return all cars): 102
Enter customer name (leave blank for 'Guest'): Osaid
Enter customer phone (optional): 03001234567

Receipt successfully saved to car_receipts/receipt_1001.txt

```

---

## Receipt Example

```text
============================================================
                Car Rental System - RECEIPT                 
============================================================

Receipt No    : 1001
Customer Name : Osaid
Phone         : 03001234567
Date & Time   : 2026-07-18 11:45:00

------------------------------------------------------------
Car ID     Model        Price/Day        Days       Subtotal
------------------------------------------------------------
102        Civic        Rs. 5500            5      Rs. 27500

Dates: 18-07-2026 to 23-07-2026

------------------------------------------------------------
                Grand Total:      Rs. 27500
============================================================

```

---

## Concepts Covered

* Functions
* Lists
* Dictionaries
* CRUD Operations
* JSON File Handling
* Persistent Data Storage
* Search Algorithms
* Menu-Driven Programming
* Input Validation
* Exception Handling
* Datetime Module
* OS Module
* Receipt Generation
* Vehicle Status Management

---

## Future Improvements

* Admin Authentication Dashboard
* Customer Accounts Management
* Discount & Promo Coupon Validation
* Fuel/Insurance Add-on Integration
* SQLite Database Migration
* GUI Version (Tkinter / PyQt)
* Analytical Utilization Reports

---

## Learning Outcomes

This project helped me practice:

* JSON structural data handling
* State tracking and database persistence
* Terminal-based CRUD execution mechanics
* Date arithmetic workflows (`datetime` delta management)
* File stream write procedures for logs generation
* Exception validation patterns
* Object tracking configurations

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400
