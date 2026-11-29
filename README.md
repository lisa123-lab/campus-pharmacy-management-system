# Multi-Branch Campus Pharmacy Inventory, Dispensing and Reporting System

## Project Information

**Institution:** Uganda Christian University (UCU)
**Course:** CSC2105 â€“ Object-Oriented Programming Using Python
**Academic Period:** Advent 2026
**Project:** Multi-Branch Campus Pharmacy Inventory, Dispensing and Reporting System

## 1. Project Description

This project is a Python-based pharmacy management system designed to manage medicine inventory across multiple campus pharmacy branches, process prescriptions, control medicine dispensing and generate low-stock reports.

The system applies Object-Oriented Programming (OOP), SQLite for persistent data storage and Tkinter for its graphical user interface.

It supports medicine registration, branch management, stock receipt, prescription creation, prescription dispensing, prescription cancellation and low-stock monitoring.

## 2. Technologies Used

- Python 3
- SQLite
- Tkinter
- Git and GitHub

The application uses Python standard-library modules and does not require third-party packages for normal operation.

## 3. Project Structure

```text
CampusPharmacySystem/
â”‚
â”œâ”€â”€ data/                  # Local SQLite database storage
â”œâ”€â”€ database/              # Database connection, schema and sample data
â”‚   â”œâ”€â”€ db.py
â”‚   â”œâ”€â”€ schema.sql
â”‚   â””â”€â”€ seed_data.py
â”‚
â”œâ”€â”€ docs/                  # Design documentation and diagrams
â”‚   â”œâ”€â”€ diagrams/
â”‚   â”œâ”€â”€ test_evidence/
â”‚   â””â”€â”€ design_package.md
â”‚
â”œâ”€â”€ gui/                   # Tkinter graphical interface
â”œâ”€â”€ models/                # Object-oriented domain classes
â”œâ”€â”€ services/              # Business logic and database operations
â”œâ”€â”€ tests/                 # Automated tests
â”‚
â”œâ”€â”€ .gitignore
â”œâ”€â”€ README.md
â””â”€â”€ requirements.txt
```

## 4. System Requirements

- Python 3 installed.
- Tkinter available with the Python installation.
- SQLite support through Python's standard library.
- Git (optional, for cloning the repository).

No third-party Python packages are required to run the application.

## 5. Database Initialisation and Sample Data

The application uses SQLite for persistent storage.

To create the database tables and populate the database with fictional sample records, open a terminal in the project root directory and run:

```powershell
python -m database.seed_data
```

The initialisation script creates the required database structure and adds sample records, including:

- Two sample pharmacy branches.
- Three sample medicines, including a controlled medicine.
- One simulated authorised prescriber.
- Six branch stock records.

The script checks for existing records before inserting sample data, helping prevent duplicate records when it is run again.

The database is stored at:

```text
data/pharmacy.db
```

The database tables are defined in `database/schema.sql`.

## 6. Running the Application

From the project root directory, run:

```powershell
python -m gui.main_window
```

The Tkinter application opens with the pharmacy management dashboard.

Use the available interface to access the supported inventory, prescription, dispensing and low-stock functions.

## 7. Running Automated Tests

The project uses pytest-style automated tests.

From the project root directory, run:

```powershell
python -m pytest -q
```

The test suite covers the database, domain models, pharmacy service operations, stock management, prescriptions, dispensing and low-stock functionality.

## 8. Implemented Functionality

The system includes:

- Medicine registration with validation of medicine codes, prices and reorder levels.
- Multiple pharmacy branch records.
- Branch-specific stock management.
- Stock receipt and quantity validation.
- Prescription creation with multiple medicine lines.
- Prescription status management: pending, dispensed and cancelled.
- Controlled-medicine authorisation using a simulated prescriber allow-list.
- Atomic prescription dispensing with transaction rollback when stock is insufficient.
- Prevention of repeat dispensing and dispensing of cancelled prescriptions.
- Low-stock reporting based on quantities at or below reorder levels.
- Tkinter graphical interface connected to the service layer and SQLite database.

## 9. Development and Milestone Progress

- **Milestone 1:** System analysis, requirements and design documentation completed.
- **Milestone 2:** OOP models, SQLite schema, service operations and automated tests implemented.
- **Milestone 3:** Tkinter graphical interface, inventory management, prescription dispensing and low-stock reporting implemented and tested.
- **Milestone 4:** Live demonstration and individual oral defence to be conducted.
- **Milestone 5:** Final project report and submission documentation to be completed.

## 10. Documentation and Evidence

Project documentation and supporting evidence are maintained in the `docs/` directory.

This includes:

- System design package.
- UML class diagram.
- Use-case diagram.
- Prescription dispensing workflow.
- Screenshots of selected application functions.
- Test evidence.

## 11. Privacy and Sample Data

The application uses fictional patient identifiers and simulated prescriber records for demonstration and testing.

No real patient medical records are required.

## 12. Repository

**GitHub Repository:**
https://github.com/lisa123-lab/campus-pharmacy-management-system
