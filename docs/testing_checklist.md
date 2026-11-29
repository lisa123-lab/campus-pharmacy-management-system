# Campus Pharmacy System – Testing Checklist
## Test Environment
- Python 3
- Tkinter GUI
- SQLite database
- pytest
## Automated Tests
Run from the project root:
`python -m pytest -q`
Recorded result: 13 passed.
Coverage includes:
- Branch and medicine models
- Database operations
- Stock management
- Prescription creation and validation
- Prescriber authorisation
- Prescription dispensing and cancellation
- Low-stock reporting
## Manual Test Results
| Test | Expected result | Result |
|---|---|---|
| Launch application | Dashboard opens | Passed |
| Register medicine | Medicine saved | Passed |
| Receive stock | Stock increases | Passed |
| Create multi-item prescription | Prescription created as pending | Passed |
| Dispense with insufficient stock | Rejected; no partial deduction | Passed |
| Receive stock and dispense | Prescription dispensed; stock deducted | Passed |
| Dispense twice | Second attempt rejected | Passed |
| Cancel pending prescription | Status changes to cancelled | Passed |
| Dispense cancelled prescription | Attempt rejected | Passed |
| Controlled medicine without prescriber code | Attempt rejected | Passed |
| Prescription quantity zero | Attempt rejected | Passed |
| View low-stock report | Correct report displayed | Passed |
## Transaction Verification
An insufficient-stock dispensing attempt was rejected. The prescription remained pending and the other medicine's stock remained unchanged, confirming rollback of the transaction.
## Evidence
Screenshots are stored in `docs/test_evidence/`:
- dashboard.PNG
- register medicine.PNG
- register medicine2.PNG
- stock_receipt.png
## Summary
The automated suite recorded 13 passing tests. Manual tests confirmed the main registration, stock, prescription, dispensing, cancellation and reporting workflows.
