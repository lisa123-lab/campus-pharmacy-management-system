
# CSC2105: Object-Oriented Programming Using Python

# Multi-Branch Campus Pharmacy Inventory,
# Dispensing and Reporting System

## MILESTONE ONE: REQUIREMENTS AND OBJECT-ORIENTED DESIGN

**Institution:** Uganda Christian University  
**Faculty:** Faculty of Engineering, Design and Technology  
**Department:** Computing and Technology  
**Programme:** Bachelor of Science in Data Science  
**Course Code:** CSC2105  
**Course Name:** Object-Oriented Programming Using Python  
**Academic Semester:** Advent 2026

---

## 1. Problem Statement

Uganda Christian University Health Services operates a
campus pharmacy with multiple dispensing points, including
the Main Campus Pharmacy and satellite clinics.

Managing medicine inventory across multiple branches
requires accurate tracking of stock quantities, medicine
prices, prescriptions and dispensing activities.

A major challenge in this environment is ensuring that
each branch maintains accurate stock records while
preventing errors such as dispensing more medicine than
is available, dispensing controlled medicines without
authorised prescribers, and processing the same
prescription more than once.

Manual inventory management can make it difficult to
identify medicines requiring restocking and maintain
consistent records across different dispensing points.

This project proposes the development of a Multi-Branch
Campus Pharmacy Inventory, Dispensing and Reporting
System using Python and object-oriented programming.

The system will provide a desktop interface through
Tkinter and use SQLite for persistent data storage.
It will support medicine registration, branch management,
stock receipt, prescription creation, prescription
dispensing and low-stock reporting.

The application will enforce validation rules to maintain
data accuracy and ensure that dispensing operations are
performed safely and consistently. In particular,
controlled medicines will require an authorised
prescriber, and dispensing transactions will use database
transactions to ensure that stock updates either succeed
completely or are rolled back.

The proposed system aims to improve inventory accuracy,
support reliable dispensing operations and provide
centralised management of pharmacy activities across
multiple branches.


## 2. System Requirements

### 2.1 Functional Requirements

The system shall provide the following functional capabilities:

| ID | Requirement |
|---|---|
| FR-01 | Register medicines with unique codes, names, positive unit prices and non-negative integer reorder levels. |
| FR-02 | Register and maintain pharmacy branches. |
| FR-03 | Maintain separate stock quantities for each medicine at each branch. |
| FR-04 | Receive additional stock at a selected branch. |
| FR-05 | Prevent stock quantities from becoming negative. |
| FR-06 | Create prescriptions with fictional patient identifiers, a branch and one or more medicine lines. |
| FR-07 | Maintain prescription statuses: pending, dispensed and cancelled. |
| FR-08 | Validate medicine availability before dispensing. |
| FR-09 | Verify prescriber codes against a simulated allow-list before dispensing controlled medicines. |
| FR-10 | Allow ordinary medicines to be dispensed without controlled-medicine authorisation checks. |
| FR-11 | Process dispensing operations atomically using SQLite transactions. |
| FR-12 | Roll back all stock changes if any prescription line cannot be fulfilled. |
| FR-13 | Prevent cancelled or previously dispensed prescriptions from being dispensed again. |
| FR-14 | Identify and display medicines whose branch stock is at or below the reorder level. |
| FR-15 | Persist medicine, branch, stock and prescription records using SQLite. |

### 2.2 Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | The system shall be developed using Python 3. |
| NFR-02 | The system shall apply object-oriented programming principles, including encapsulation, inheritance, overriding and polymorphism. |
| NFR-03 | The system shall provide a desktop graphical interface using Tkinter. |
| NFR-04 | The system shall use SQLite for persistent data storage. |
| NFR-05 | The system shall maintain data consistency during dispensing operations. |
| NFR-06 | The interface shall provide understandable validation and error messages. |
| NFR-07 | The application shall use a modular and maintainable code structure. |
| NFR-08 | The application shall use fictional patient identifiers and simulated prescriber information to protect privacy. |
| NFR-09 | The application shall use Python's standard library unless an external package is approved in writing by the lecturer. |

### 2.3 Requirements Interpretation

The system will maintain stock independently for each pharmacy branch. A medicine registered in the system may therefore have different stock quantities at different dispensing locations.

Prescriptions will support multiple medicine lines and will be associated with a specific branch. Before dispensing, the system will validate the prescription status, medicine availability and prescriber authorisation where controlled medicines are involved.

Dispensing will be performed within a single SQLite database transaction. If any medicine cannot be supplied, all changes made during that dispensing attempt will be rolled back, leaving the prescription pending.

Low-stock reporting will compare the available quantity of each medicine at a particular branch against its assigned reorder level.


## 3. Use-Case Analysis

### 3.1 System Actors

The system identifies three main actors:

1. **Pharmacy Administrator:** Responsible for registering medicines and branches and maintaining the simulated prescriber allow-list.

2. **Pharmacy Staff:** Responsible for receiving stock, creating prescriptions, dispensing medicines, viewing low-stock reports and cancelling prescriptions.

3. **Prescriber:** An external actor who provides a prescriber code that the system checks against its simulated authorisation allow-list when controlled medicines are prescribed.

The prescriber does not require direct access to the application. Their involvement is represented through the provision and validation of a prescriber code.

### 3.2 Use Cases

| ID | Use Case | Primary Actor |
|---|---|---|
| UC-01 | Register Medicine | Pharmacy Administrator |
| UC-02 | Register Branch | Pharmacy Administrator |
| UC-03 | Receive Stock | Pharmacy Staff |
| UC-04 | Create Prescription | Pharmacy Staff |
| UC-05 | Validate Prescription | Pharmacy Staff / System |
| UC-06 | Dispense Prescription | Pharmacy Staff |
| UC-07 | Verify Prescriber Authorisation | System |
| UC-08 | View Low-Stock Report | Pharmacy Staff |
| UC-09 | Cancel Prescription | Pharmacy Staff |
| UC-10 | Maintain Prescriber Allow-List | Pharmacy Administrator |

### 3.3 Use-Case Diagram

The use-case diagram is provided in the project documentation under:

docs/diagrams/use_case_diagram.md

It illustrates the interactions between the system and its three identified actors.


## 4. Prescription Dispensing Workflow

### 4.1 Workflow Description

The dispensing process begins when pharmacy staff select a prescription. The system starts a database transaction and checks whether the prescription exists and has a pending status.

The system then retrieves the prescription lines and checks whether the selected branch has sufficient stock for every requested medicine. If the prescription contains controlled medicine, the prescriber code must also be checked against the simulated authorisation allow-list.

Once all validation checks pass, the system deducts the required quantities from the branch stock and updates the prescription status to dispensed. These changes are committed together in the database.

If any validation fails, the transaction is rolled back. No stock deductions or prescription updates from that attempt are saved. The system displays the reason for rejection and leaves the prescription's existing status unchanged.

### 4.2 Transaction Rules

The dispensing operation shall follow these rules:

1. A prescription must exist before it can be dispensed.
2. Only prescriptions with a pending status may be dispensed.
3. Every medicine line must have sufficient stock at the selected branch.
4. Controlled medicines require a valid prescriber code from the simulated allow-list.
5. Ordinary medicines do not require prescriber authorisation.
6. All stock deductions and the prescription status update must succeed within one database transaction.
7. If any operation fails, the transaction must be rolled back.
8. A prescription must not be dispensed more than once.

### 4.3 Workflow Diagram

The dispensing workflow is documented in:

docs/diagrams/dispensing_workflow.md

### 4.4 Importance of Atomic Transactions

Atomic transactions protect the accuracy of branch stock records. For example, if a prescription contains two medicines and the branch has enough stock for the first medicine but insufficient stock for the second, the system must not deduct the first medicine and then reject the second. The entire operation must fail without changing either stock quantity.

This ensures that dispensing is treated as one complete operation rather than a series of independent stock deductions.


## 5. Object-Oriented Class Design

### 5.1 Main Classes and Responsibilities

The system is organised into domain, service, database and interface classes.

- **Medicine:** Defines shared medicine information and behaviour.
- **OrdinaryMedicine:** Represents medicines that do not require prescriber authorisation.
- **ControlledMedicine:** Represents medicines that require prescriber authorisation.
- **Branch:** Represents an individual pharmacy dispensing location.
- **Stock:** Maintains the quantity of a medicine available at a particular branch.
- **Prescription:** Stores the fictional patient identifier, branch, prescription lines, prescriber code and dispensing status.
- **PrescriptionLine:** Stores a medicine and its requested quantity within a prescription.
- **PharmacyService:** Coordinates business operations, validates requests and manages dispensing workflows.
- **PharmacyDatabase:** Handles SQLite connections, table creation and database queries.
- **PharmacyApp:** Provides the Tkinter interface through which pharmacy staff interact with the system.

### Abstract Class and Polymorphism

The Medicine class will be implemented as an abstract base class using Python's `abc` module. It will define the common attributes and behaviour shared by all medicines, including an abstract `requires_authorisation()` method. The OrdinaryMedicine and ControlledMedicine subclasses will override this method to return False and True respectively. This demonstrates inheritance and method overriding. It also allows the dispensing service to check authorisation requirements polymorphically without needing to handle each medicine type separately.

### 5.2 Inheritance and Polymorphism

The design uses `Medicine` as an abstract parent class, with `OrdinaryMedicine` and `ControlledMedicine` as subclasses.

Both subclasses inherit common medicine attributes, including the medicine code, name, unit price and reorder level.

The subclasses override the `requires_authorisation()` method. `OrdinaryMedicine` returns `False`, while `ControlledMedicine` returns `True`.

The dispensing service can call this method without needing separate authorisation logic for every medicine type. This demonstrates method overriding and polymorphism.

### 5.3 Encapsulation

The design protects important object data by using private attributes and controlled access through methods and properties.

For example, medicine prices and reorder levels will be validated before they are accepted. Stock quantities will be changed through `receive_stock()` and `remove_stock()` methods rather than unrestricted direct assignment.

This helps prevent invalid values, including negative stock quantities and non-positive medicine prices.

### 5.4 Class Relationships

A branch can have multiple stock records, and a medicine can appear in stock records at multiple branches. The `Stock` class therefore connects a medicine to a branch and stores the quantity available at that location.

A prescription contains one or more prescription lines. Each line refers to a medicine and specifies the requested quantity. Each prescription also belongs to one branch.

The `PharmacyService` uses `PharmacyDatabase` to persist and retrieve information. `PharmacyApp` communicates with the service rather than directly manipulating database records.

### 5.5 UML Class Diagram

The UML class diagram is provided in:

docs/diagrams/class_diagram.md


## 6. System Invariants

System invariants are conditions that must remain true throughout the operation of the pharmacy system. They protect data accuracy, enforce domain rules and prevent invalid dispensing operations.

### 6.1 Medicine Invariants

1. Every medicine must have a unique, non-empty code.
2. Every medicine must have a non-empty name.
3. The unit price must always be greater than zero.
4. The reorder level must always be a non-negative integer.

### 6.2 Branch and Stock Invariants

5. Every stock record must refer to an existing branch and medicine.
6. Stock quantities must always be non-negative integers.
7. A medicine must have at most one stock record per branch.
8. Stock quantities must be maintained independently for each branch.

### 6.3 Prescription Invariants

9. Every prescription must contain a fictional patient identifier and refer to a valid branch.
10. Every prescription must contain at least one medicine line.
11. Each prescription line must refer to a valid medicine and have a positive integer quantity.
12. Prescription status must be limited to pending, dispensed or cancelled.
13. A dispensed prescription must not be dispensed again.
14. A cancelled prescription must not be dispensed.

### 6.4 Authorisation Invariants

15. Controlled medicines may only be dispensed when the prescriber code exists in the simulated authorisation allow-list.
16. Ordinary medicines do not require prescriber authorisation.

### 6.5 Transaction Invariants

17. Stock deductions and the change of prescription status to dispensed must succeed together within one database transaction.
18. If any prescription line cannot be fulfilled, the entire dispensing transaction must be rolled back and the prescription must remain pending.

### 6.6 Enforcement Responsibilities

| Class or Component | Enforcement Responsibility |
|---|---|
| Medicine | Medicine code, name, price and reorder-level validation |
| Branch | Valid branch identity and details |
| Stock | Valid stock quantities and branch-specific stock management |
| Prescription | Patient identifier, prescription lines and valid status transitions |
| PrescriptionLine | Valid medicine reference and positive quantity |
| PharmacyService | Dispensing validation, prescriber authorisation and transaction coordination |
| PharmacyDatabase | Database constraints, referential integrity and transaction management |

The application will enforce important rules through Python validation and SQLite constraints. This provides protection at both the application and database levels.


## 7. SQLite Entity Outline

The system will use SQLite as its relational database management system. The database will consist of six main tables: branches, medicines, stock, prescriptions, prescription_lines and authorised_prescribers.

### 7.1 Database Tables

**Branches**

Stores information about the pharmacy dispensing locations. Each branch has a unique branch identifier, branch name and location.

**Medicines**

Stores medicine details, including a unique medicine code, name, unit price, reorder level and medicine type. The medicine type distinguishes ordinary medicines from controlled medicines.

**Stock**

Stores the quantity of each medicine available at each branch. It uses a composite primary key consisting of branch_id and medicine_code to ensure that each medicine has only one stock record per branch.

**Prescriptions**

Stores prescription information, including a unique prescription identifier, fictional patient identifier, branch, optional prescriber code and prescription status. Valid prescription statuses are pending, dispensed and cancelled.

**Prescription_Lines**

Stores the individual medicines and quantities belonging to each prescription. Each line references an existing prescription and medicine. A unique constraint on prescription_id and medicine_code prevents duplicate medicine entries within the same prescription.

**Authorised_Prescribers**

Stores fictional prescriber codes used to verify authorisation for controlled medicines. The is_active field indicates whether a prescriber code is currently authorised.

### 7.2 Primary and Foreign Keys

The database will use primary keys to uniquely identify records and foreign keys to maintain relationships between tables.

- branches: branch_id is the primary key.
- medicines: medicine_code is the primary key.
- stock: branch_id and medicine_code form a composite primary key and are foreign keys referencing branches and medicines respectively.

- prescriptions: prescription_id is the primary key; branch_id references branches, and prescriber_code optionally references authorised_prescribers. The prescriber_code field may be NULL for prescriptions that do not require prescriber authorisation.

- prescription_lines: line_id is the primary key; prescription_id references prescriptions and medicine_code references medicines.
- authorised_prescribers: prescriber_code is the primary key.

### 7.3 Database Constraints and Validation
The system will enforce data integrity through SQLite constraints and application-level validation. Database constraints will protect record relationships and valid field values, while PharmacyService will enforce business rules that cannot be guaranteed through ordinary table constraints.


1. Medicine codes and branch names must be unique.
2. Medicine names and required branch details cannot be empty.
3. Medicine unit prices must be greater than zero.
4. Reorder levels and stock quantities cannot be negative.
5. Prescription line quantities must be positive integers.
6. Medicine types must be either ordinary or controlled.
7. Prescription statuses must be pending, dispensed or cancelled.
8. Each stock record must reference an existing branch and medicine.
9. Each prescription line must reference an existing prescription and medicine.
10. Prescriber authorisation records must use fictional identifiers.
11. A prescription must contain at least one prescription line before it can be saved.
This rule will be enforced by PharmacyService before the prescription is saved because an ordinary SQLite CHECK constraint cannot validate the existence of related records in another table.
12. A non-null prescriber code must reference an existing record in the authorised_prescribers table.

The application must verify that a prescriber code is active (is_active = 1) before authorising controlled medicine dispensing. A foreign key alone only confirms that the prescriber code exists.

SQLite foreign-key enforcement will be enabled whenever a database connection is created. Application-level validation will also be implemented to provide understandable error messages.

### 7.4 Database Relationships

The database will implement the following relationships:

- One branch can have multiple stock records.
- One medicine can have multiple stock records across different branches.
- One branch can have multiple prescriptions.
- One prescription contains one or more prescription lines.
- One medicine can appear in multiple prescription lines.
- Controlled medicine dispensing requires verification against the authorised_prescribers table.

The database design supports branch-specific inventory management, prescription processing, controlled medicine authorisation and low-stock reporting.


## 8. Tkinter Graphical User Interface Design

The system will use Python's Tkinter library to provide a desktop graphical user interface. The interface will be organised around a main dashboard that provides navigation to the major pharmacy operations.

### 8.1 Main Dashboard

The dashboard will provide access to medicine management, branch management, stock receiving, prescription management, dispensing, low-stock reporting and prescriber authorisation management. It will also display basic system information such as the number of registered medicines, branches and pending prescriptions.

### 8.2 Application Screens


| Screen | Main Functions |
|---|---|
| Main Dashboard | Provides navigation and displays basic system summaries. |
| Register Medicine | Captures medicine code, name, unit price, reorder level and medicine type. |
| Register Branch | Captures branch name and location. |
| Receive Stock | Allows staff to select a branch and medicine, enter a quantity and update stock. |
| Prescription Management | Allows staff to create prescriptions, view existing prescriptions and cancel eligible pending prescriptions. |
| Dispense Prescription | Displays pending prescriptions, validates stock and prescriber authorisation, and processes dispensing. |
| Low-Stock Report | Displays medicines whose available quantities are at or below their branch-specific reorder levels. |
| Prescriber Allow-List Management | Allows the project administrator or designated operator to add, view, activate or deactivate fictional prescriber codes. This milestone models the administrator's operational responsibility; login and role-based access control are outside the current project scope unless required by the lecturer. |

### 8.3 Prescription Management

The Prescription Management screen will allow pharmacy staff to create new prescriptions and view existing prescription records. Staff may cancel prescriptions that are still pending. Cancelled or already dispensed prescriptions cannot be dispensed again. Each new prescription must contain at least one medicine line before it can be saved.


### 8.4 GUI and Application Logic Integration

The PharmacyApp class will manage the Tkinter windows, forms, buttons and user interactions. It will collect user input and call the appropriate methods in PharmacyService.

PharmacyService will handle business rules and coordinate operations with PharmacyDatabase. PharmacyDatabase will manage SQLite queries, constraints and transactions.

This separation ensures that the graphical interface does not directly handle database operations or contain the main business logic.

### 8.5 Input Validation and Feedback

The GUI will validate required fields and display understandable messages when users enter invalid information. Examples include negative stock quantities, missing medicine codes, invalid prescription quantities and unavailable stock.

Successful operations will display confirmation messages. Failed dispensing operations will display the reason for rejection without changing stock quantities.


## 9. Requirements Traceability Matrix

The requirements traceability matrix connects the functional and non-functional requirements to the system's classes, database tables, graphical interface and verification methods. It ensures that every identified requirement is addressed in the design and can be tested during implementation.

### 9.1 Functional Requirements Traceability

| ID | Requirement | Responsible Classes | Database Tables | GUI Screen |
|---|---|---|---|---|
| FR-01 | Register medicines | Medicine, PharmacyService | medicines | Register Medicine |
| FR-02 | Register branches | Branch, PharmacyService | branches | Register Branch |
| FR-03 | Maintain branch-specific stock | Stock, PharmacyService | stock | Receive Stock, Dispense Prescription, Low-Stock Report |
| FR-04 | Receive stock | Stock, PharmacyService | stock | Receive Stock |
| FR-05 | Prevent negative stock | Stock, PharmacyService | stock | Receive Stock, Dispense Prescription |
| FR-06 | Create prescriptions | Prescription, PrescriptionLine, PharmacyService | prescriptions, prescription_lines | Prescription Management |
| FR-07 | Maintain prescription status | Prescription, PharmacyService | prescriptions | Prescription Management |
| FR-08 | Validate stock before dispensing | PharmacyService, Stock | stock, prescription_lines | Dispense Prescription |
| FR-09 | Verify controlled medicine prescribers | ControlledMedicine, PharmacyService | authorised_prescribers | Dispense Prescription |
| FR-10 | Exempt ordinary medicines from authorisation | OrdinaryMedicine | medicines | Dispense Prescription |
| FR-11 | Use atomic dispensing transactions | PharmacyService, PharmacyDatabase | stock, prescriptions | Dispense Prescription |
| FR-12 | Roll back unsuccessful dispensing | PharmacyService, PharmacyDatabase | stock, prescriptions | Dispense Prescription |
| FR-13 | Prevent repeat dispensing | Prescription, PharmacyService | prescriptions | Prescription Management, Dispense Prescription |
| FR-14 | Generate low-stock reports | Stock, PharmacyService | stock, medicines | Low-Stock Report |
| FR-15 | Persist system records | PharmacyDatabase | All six tables | All screens |

### 9.2 Non-Functional Requirements Traceability

| ID | Requirement | Design Element | Verification Method |
|---|---|---|---|
| NFR-01 | Use Python 3 | Entire application | Run application using Python 3 |
| NFR-02 | Apply object-oriented programming principles | Class hierarchy, encapsulation and polymorphism | Inspect class structure and test overridden methods |
| NFR-03 | Provide a graphical interface | PharmacyApp and Tkinter | Launch and navigate application screens |
| NFR-04 | Use SQLite for persistent storage | PharmacyDatabase | Verify records remain after restarting the application |
| NFR-05 | Maintain data consistency | Database constraints and transactions | Test invalid operations and transaction rollback |
| NFR-06 | Provide understandable validation messages | GUI validation and error handling | Submit invalid input and inspect feedback |
| NFR-07 | Maintain modular code | Project folder structure | Inspect separation of models, services, database and GUI |
| NFR-08 | Use fictional identifiers | Prescription and prescriber records | Inspect sample data and test records |
| NFR-09 | Use standard library only unless an additional package is approved | Python imports and dependency list | Inspect dependencies and confirm compliance |

### 9.3 Requirement Verification Approach

Each requirement will be verified through appropriate functional tests, database checks, GUI checks or code inspection.

For example, FR-12 requires the system to roll back all stock changes if any prescription line cannot be fulfilled. This will be tested using a prescription containing two medicines where one has sufficient stock and the other has insufficient stock.

The expected result is that dispensing is rejected, neither medicine's stock quantity changes, and the prescription remains pending. This verifies that dispensing is processed as one atomic database transaction.

The traceability matrix will be used throughout implementation and testing to confirm that all requirements have been addressed.
