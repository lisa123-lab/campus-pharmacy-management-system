# Development Improvements and Limitations
## 1. Improvements Made During Development
The following improvements were incorporated as the system progressed from design to implementation:
1. **Database persistence:** SQLite was integrated so that branches, medicines, stock, prescribers and prescriptions can be stored beyond an individual application session.
2. **Input validation:** Validation was added to enforce positive medicine prices, non-negative reorder levels and positive prescription quantities.
3. **Stock integrity:** Stock receipt and dispensing operations enforce stock constraints to prevent negative inventory.
4. **Atomic dispensing:** Dispensing uses database transactions. If any medicine in a prescription is unavailable, the operation is rolled back to prevent partial stock deductions.
5. **Prescription status control:** Pending, dispensed and cancelled statuses prevent repeated dispensing and dispensing of cancelled prescriptions.
6. **Controlled-medicine authorisation:** Controlled medicines require a prescriber code that is checked against the simulated authorised-prescriber records.
7. **Graphical interface:** A Tkinter interface was added to make the main pharmacy operations accessible without requiring users to interact directly with database commands.
8. **Testing and documentation:** Automated tests, manual functional checks, screenshots, database initialisation instructions and a testing checklist were added.
## 2. Current Limitations
The system is an academic prototype and has limitations:
- Prescriber authorisation uses simulated records rather than integration with a real medical licensing authority.
- Patient identifiers and sample records are fictional; the system is not connected to a real patient information system.
- The application uses a local SQLite database and is not designed for simultaneous use across multiple pharmacy branches over a network.
- No external payment, supplier or hospital-management integrations are implemented.
- The system has not undergone a formal security audit or deployment assessment.
- The interface is designed to demonstrate the required workflows rather than provide a production-ready pharmacy experience.
## 3. Future Improvements
Possible future enhancements include:
- Secure user authentication and role-based access control.
- A centralised database for synchronising multiple branches.
- Audit logs recording stock changes and dispensing activities.
- More comprehensive inventory and prescription reports.
- Backup and recovery facilities.
- Integration with verified prescriber and patient-management systems, subject to appropriate authorisation and privacy safeguards.
- Further usability and security testing.
## 4. Development Reflection
The project demonstrates how object-oriented programming, database persistence and a graphical interface can be combined to address a practical inventory and prescription-management problem.
Particular attention was given to data validation, stock integrity and transaction handling because errors in these areas could lead to inaccurate inventory records or invalid dispensing operations.
The implementation provides a foundation for further development, while the limitations identified above distinguish the current academic prototype from a production pharmacy-management system.
