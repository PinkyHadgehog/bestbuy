# 🛒 Best Buy – Inventory & Order Management System

A Python-based command-line application for managing product
inventory and processing customer orders.

The project was developed as part of a software engineering
training program, with a focus on object-oriented programming,
business logic, input validation, exception handling, and
automated software testing.

## Features

- Interactive command-line interface (CLI)
- Product catalogue with pricing and stock information
- Product activation and deactivation
- Automatic product reactivation after restocking
- Inventory management and stock calculation
- Order processing and total price calculation
- Order quantity and availability validation
- Multiple-product order support at the business logic level
- Aggregation of duplicate order items
- Inventory consistency through pre-order validation
- Exception handling for invalid user input
- 29 automated unit tests

## Tech Stack

- Python
- Object-Oriented Programming (OOP)
- unittest
- Git & GitHub

## Application Architecture

The application separates user interaction, product logic,
and store management into dedicated modules.

| Module | Responsibility |
|---|---|
| main.py | Command-line interface and application initialization |
| products.py | Product model, validation, pricing and stock management |
| store.py | Inventory management and order processing |
| test_bestbuy.py | Automated unit tests |
| test_manual.py | Initial manual validation tests |

## Business Logic

### Product Management

The Product class manages individual product attributes,
pricing, stock quantities, and availability.

Products are automatically deactivated when their stock
reaches zero and reactivated when inventory is replenished.

### Inventory Management

The Store class manages a collection of product objects,
calculates total inventory, and filters available products.

### Order Processing

Orders are validated before inventory is modified.

The validation process checks:

- Product availability
- Product membership in the store
- Valid order quantities
- Sufficient stock
- Combined quantities for duplicate order items

This prevents partial inventory updates when an order
fails one of the defined validation rules.

## Application Menu

```text
1. List all products in store
2. Show total amount in store
3. Make an order
4. Quit
```

The application uses in-memory inventory data initialized
at startup. No external database is required.

## Getting Started

### Requirements

- Python 3.9 or higher
- Git (for cloning the repository)

No external Python packages are required.

### Clone the Repository

```bash
git clone https://github.com/PinkyHadgehog/bestbuy.git
cd bestbuy
```

### Run the Application

```bash
python3 main.py
```

## Automated Testing

The project includes 29 automated unit tests implemented
using Python's built-in unittest framework.

### Run Tests

```bash
python3 -m unittest test_bestbuy -v
```

### Test Results

| Test Suite | Tests | Passed |
|---|---:|---:|
| Product Class | 15 | 15 |
| Store Class | 14 | 14 |
| Total | 29 | 29 |

All 29 tests passed in the latest local test run.

### Tested Scenarios

- Product initialization
- Invalid product attributes
- Successful and unsuccessful purchases
- Insufficient inventory
- Product activation and deactivation
- Product restocking
- Inventory calculations
- Adding and removing products
- Single and multiple-product orders
- Duplicate order items
- Invalid order quantities
- Inventory consistency after rejected orders

## Technical Highlights

- Object-oriented programming
- Object composition
- Separation of concerns
- Modular application structure
- Business logic implementation
- Input validation
- Exception handling
- Data consistency
- Type hints and docstrings
- Automated unit testing

## Project Scope

This is an educational software engineering project
simulating inventory management and order processing
for a retail store.

It is not affiliated with the Best Buy retail company.