# Smart Delivery Management System

A simple **console application** written in Python (OOP Assignment 01) that manages shipments, delivery addresses, prices and shipment searching for a delivery company.

## Features

- **DeliveryAddress**: stores city, street and building number, and returns the full address with `get_full_address()`.
- **Shipment**: private fields with getters/setters and validation, a read-only tracking code, a private fee setter, and a calculated estimated cost.
- **DeliveryCenter**: stores up to 10 shipments, with an indexer (`center[i]`) and `add_shipment()`.
- **Search** for a shipment by tracking code.
- **Copy demo** showing how a `DeliveryAddress` copy is independent from the original.

## OOP Concepts Used

- Classes and objects, constructors (`__init__`)
- Encapsulation (private attributes `__x`, getters and setters)
- Input validation
- Indexer (`__getitem__` / `__setitem__`)
- Object copying (`copy.copy`)

## Estimated Cost

```
EstimatedCost = DeliveryFee + (Weight * 5)
```

## How to Run

Requires Python 3.

```bash
python AssignmentTemplate.py
```

## Sample Output

```
Enter Shipment 1 Data
Tracking Code: SH-101
Description: Laptop
Weight: 3
Delivery Fee: 100
City: Cairo
Street: Tahrir Street
Building Number: 15

Shipment added successfully.

--- All Shipments ---
Tracking Code: SH-101
Description: Laptop
Weight: 3 KG
Delivery Fee: 100 EGP
Destination: 15 Tahrir Street, Cairo
Estimated Cost: 115 EGP

Enter a tracking code to search: SH-101
Shipment found: SH-101 - Laptop

--- DeliveryAddress Copy ---
Original: 15 Tahrir Street, Cairo
Copy: 99 Corniche Street, Alexandria
```

## Project Structure

```
.
├── AssignmentTemplate.py
└── README.md
```
