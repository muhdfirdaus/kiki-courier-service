# Kiki Courier Service

A command-line application designed to help Kiki manage her first-time entrepreneurship venture: a distance courier service in the city of Koriko. This tool estimates delivery costs based on package metrics and offers, and calculates delivery times by optimizing shipments and vehicle scheduling.

## Features

- **Cost Estimation**: Calculates shipping costs based on base delivery cost, package weight, and distance.
- **Offer Validation**: Automatically applies eligible discounts (`OFR001`, `OFR002`, `OFR003`) based on distance and weight criteria.
- **Time Estimation**: Optimizes package groupings (shipments) to maximize vehicle usage and provides estimated delivery times for all packages.

## Prerequisite

- Python 3.7+

## Project Structure

- `models.py`: Domain models (`Package`, `Offer`) and validation logic.
- `services.py`: Business logic for shipment optimization and scheduling.
- `main.py`: CLI entry point and I/O handling.
- `test_courier.py`: Automated unit tests for core logic and edge cases.

## How to Run the Application

There are two ways to provide input to the application:

### Option 1: Using Sample Files (Automated)
This is the easiest way to test the application using the predefined samples.
```bash
# Problem 1: Delivery Cost Estimation
python main.py < input1.txt

# Problem 2: Delivery Time Estimation
python main.py < input2.txt
```

### Option 2: Manual Input (Live Terminal)
Use this if you want to key in data line-by-line yourself.

1. **Start the app**: `python main.py`
2. **Key in the data**: Header first, then packages, then constraints (for Problem 2).

## Running Tests

We use Python's built-in `unittest` framework. To run the automated test suite:
```bash
python test_courier.py
```

You can verify the logic using the sample scripts:
```powershell
# On Windows PowerShell
Get-Content input1.txt | python main.py
Get-Content input2.txt | python main.py
```

## Assumptions & Tradeoffs

- **Shipment Optimization**: The current implementation uses a recursive approach to find the optimal combination of packages for each trip (Power Set). This ensures the *best* possible grouping (max quantity, then max weight) for small sets of packages. 
- **Time Precision**: Floating point precision for time is handled with a small epsilon (`1e-9`) before truncation to ensure consistency with sample outputs where calculations might land exactly on a boundary.
- **Tie-Breaking**: When multiple shipments have the same package count and total weight, the shipment containing packages that appear earlier in the input is preferred.
- **Vehicle Selection**: Vehicles are selected based on the earliest available time. If multiple vehicles are available at the same time, the one with the lowest internal index is chosen.

## Future Improvements

- **Scalability**: For $N > 20$ packages, the recursive shipment optimization ($2^n$) should be replaced with a Dynamic Programming (0/1 Knapsack variant) or a Greedy approximation to maintain performance.
- **Validation**: Add more robust input validation and error messaging for malformed input lines.
- **Interactive Mode**: Implement a more user-friendly interactive CLI prompt or a structured configuration file for Offers.
