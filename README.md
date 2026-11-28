
# Multi-Branch Campus Pharmacy Management System

## Project Information

**Institution:** Uganda Christian University (UCU)  
**Course:** CSC2105 – Object-Oriented Programming Using Python  
**Academic Period:** Advent 2026  
**Project:** Multi-Branch Campus Pharmacy Inventory, Dispensing and Reporting System

## Project Description

This project is a Python-based pharmacy management system designed to manage medicine inventory across multiple pharmacy branches, process prescriptions, control medicine dispensing and generate low-stock reports.

The system uses Object-Oriented Programming (OOP), SQLite for persistent data storage and Tkinter for its graphical user interface.

## Technologies Used

- Python 3
- SQLite
- Tkinter
- Git and GitHub

## Project Structure

- `database/` – Database connection management and SQL schema.
- `models/` – OOP classes for medicines, branches, stock and prescriptions.
- `services/` – Pharmacy business logic and database operations.
- `gui/` – Graphical user interface.
- `tests/` – Automated tests for models and service operations.
- `docs/` – Design documentation and system diagrams.
- `data/` – Local database storage.

## Requirements

- Python 3 installed.
- Tkinter available with the Python installation.
- SQLite support through Python's standard library.

No third-party Python packages are currently required.

## Current Development Progress

- Milestone 1: System analysis and design package completed.
- Milestone 2: OOP models, SQLite schema, service operations and automated tests implemented.
- Milestone 3: Graphical user interface development in progress.
- Milestones 4 and 5: Pending.

## Running Tests

Open a terminal in the project directory and run individual test modules using:

```powershell
python -m tests.test_database
python -m tests.test_medicine
python -m tests.test_branch
python -m tests.test_stock
python -m tests.test_prescription_line
python -m tests.test_prescription
python -m tests.test_service_registration
python -m tests.test_service_stock
python -m tests.test_service_prescribers
python -m tests.test_service_prescriptions
python -m tests.test_service_dispensing
python -m tests.test_service_low_stock
python -m tests.test_service_cancellation
```

## Development Status

The project is being developed in milestone stages. Application launch instructions and additional usage documentation will be added as the graphical interface is completed.
