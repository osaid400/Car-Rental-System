# Car Rental System

A console-based **Car Rental System** built with Python. This project demonstrates the use of functions, lists, dictionaries, loops, the `datetime` module, searching, and input validation to simulate a real car rental platform with duration-based pricing.

---

## Features

* View all cars with brand, model, category, status, and price per day
* Search cars by:
  * Car ID
  * Category
  * Brand
* Rent a car by entering pickup and return dates
* Automatic rental duration (days) calculation from dates
* View current bookings
* Update a booking (change dates or switch to a different car)
* Cancel a booking (car returned to available status)
* Calculate total bill (single booking or all bookings)
* Return car with receipt generation
* Automatic car status management (Available/Booked)
* Input validation for all user entries

---

## Technologies Used

* Python 3

---

## Concepts Covered

* Functions
* Lists
* Dictionaries
* Loops
* Conditional Statements
* User Input Validation
* Searching
* List Comprehensions
* `next()` Function
* `enumerate()` Function
* String Formatting
* `datetime` Module (`strptime`, date arithmetic)
* Duration-Based Price Calculation
* Console-Based Application Design

---

## Project Structure

```text
Car-Rental-System/
│
├── Car Rental System.py
└── README.md
```

---

## How to Run

1. Clone the repository

```bash
git clone https://github.com/osaid400/Car-Rental-System.git
```

2. Open the project folder

```bash
cd Car-Rental-System
```

3. Run the application

```bash
python "Car Rental System.py"
```

---

# Example Output

## Main Menu

```text
============ Welcome to Car Rental System ============

=============== Select the Option (0-8) ===============
1. View Cars
2. Search Car
3. Rent Car
4. View My Booking
5. Update Booking
6. Cancel Booking
7. Calculate Bill
8. Return Car
0. Exit
========================================================
```

---

## View Cars

```text
====================================================================================================
Car ID     Brand        Model            Category             Status            Price Per Day
====================================================================================================
101        Toyota       Corolla          Sedan                Available       Rs. 5000    
108        KIA          Sportage         SUV                  Available       Rs. 9000    
118        BMW          320i             Luxury               Available       Rs. 25000   
====================================================================================================
```

---

## Rent Car

```text
Enter the Car ID to book: 101

====================================================================================================
Car ID     Brand        Model            Category             Status            Price Per Day
====================================================================================================
101        Toyota       Corolla          Sedan                Available            Rs. 5000    
====================================================================================================
Enter Pickup Date (DD-MM-YYYY): 10-07-2026
Enter Return Date (DD-MM-YYYY): 14-07-2026

------------------------------------------------ Booking Details -----------------------------------------------
========================================================================================================================
Car ID     Car Model    Car Category              Price Per Day          Pickup Date       Return Date      Days
========================================================================================================================
101        Corolla      Sedan                     Rs. 5000               10-07-2026        14-07-2026          4
------------------------------------------------------------------------------------------------------------------------
                                                 Total: Rs. 20000
Car 101 booked successfully for 4 Day(s).
========================================================================================================================
```

---

## View My Booking

```text
========================================================================================================================
------------------------------------------------ Booking Details -----------------------------------------------
========================================================================================================================
Car ID     Model            Category         Price/Day        Pickup Date    Return Date      Days          Total
========================================================================================================================
101        Corolla          Sedan            Rs. 5000         10-07-2026     14-07-2026          4      Rs. 20000
------------------------------------------------------------------------------------------------------------------------
Grand Total:                                                                                Rs. 20000
========================================================================================================================
```

---

## Calculate Bill

```text
Enter Car ID to calculate bill for (or press Enter for all):

========================================================================================================================
------------------------------------------------ Bill Details (All Bookings) -----------------------------------------------
========================================================================================================================
Car ID     Model            Category         Price/Day        Pickup Date    Return Date      Days          Total
========================================================================================================================
101        Corolla          Sedan            Rs. 5000         10-07-2026     14-07-2026          4      Rs. 20000
------------------------------------------------------------------------------------------------------------------------
                                           Grand Total: Rs. 20000
========================================================================================================================
```

---

## Return Car

```text
Enter Car ID to return car (or press Enter to return all cars): 101

========================================================================================================================
----------------------------------------------------- Final Bill ----------------------------------------------------
Car ID     Car Model            Car Category         Price Per Day        Pickup Date        Return Date          Days
========================================================================================================================
101        Corolla              Sedan                Rs. 5000             10-07-2026         14-07-2026              4
------------------------------------------------------------------------------------------------------------------------
                                                 Total: Rs. 20000
========================================================================================================================
Proceed to return car? (Y/N): y

================================= RECEIPT =================================
Thank you for your booking!
Car 101 returned successfully.
                                                  Paid: Rs. 20000
=============================================================================
```

---

## Future Improvements

* Store bookings using file handling
* Save customer information
* Generate booking/invoice numbers
* Apply discounts for long-term rentals
* Add late return penalty calculation
* Add multiple payment methods
* Store rental history
* Admin panel for managing car fleet
* Database integration (SQLite/MySQL)
* Graphical User Interface (Tkinter/PyQt)

---

## Learning Outcomes

This project helped me practice:

* Designing menu-driven applications
* Working with dates using the `datetime` module
* Calculating duration-based pricing (per-day rental cost)
* Managing status (Available/Booked) across multiple records
* Searching data by multiple criteria (ID, Brand, Category)
* Updating and cancelling records safely
* Handling user input safely with validation
* Writing modular, reusable functions
* Building a complete CRUD-style console application with real-world date logic

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400