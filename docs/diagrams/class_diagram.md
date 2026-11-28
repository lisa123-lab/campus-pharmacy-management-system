
# UML Class Diagram

```mermaid
classDiagram
    class Medicine {
        <<abstract>>
        -code: str
        -name: str
        -unit_price: float
        -reorder_level: int
        +requires_authorisation() bool*
    }

    class OrdinaryMedicine {
        +requires_authorisation() bool
    }

    class ControlledMedicine {
        +requires_authorisation() bool
    }

    class Branch {
        -branch_id: int
        -branch_name: str
        -location: str
        +update_details()
    }

    class Stock {
        -quantity: int
        +receive_stock(amount: int)
        +remove_stock(amount: int)
        +is_low_stock() bool
    }

    class Prescription {
        -prescription_id: int
        -patient_identifier: str
        -status: str
        -prescriber_code: str
        +add_line(line: PrescriptionLine)
        +cancel()
        +mark_dispensed()
    }

    class PrescriptionLine {
        -quantity: int
        +get_line_total() float
    }

    class PharmacyService {
        -database: PharmacyDatabase
        +register_medicine()
        +register_branch()
        +receive_stock()
        +create_prescription()
        +dispense_prescription()
        +get_low_stock()
    }

    class PharmacyDatabase {
        -connection: sqlite3.Connection
        +create_tables()
        +execute()
        +fetch_one()
        +fetch_all()
    }

    class PharmacyApp {
        -root: Tk
        -pharmacy_service: PharmacyService
        +show_medicine_form()
        +show_stock_form()
        +show_prescription_management()
        +show_low_stock()
        +show_branch_form()
        +show_prescriber_allow_list()
    }

    Medicine <|-- OrdinaryMedicine
    Medicine <|-- ControlledMedicine

    Branch "1" -- "0..*" Stock : has
    Medicine "1" -- "0..*" Stock : stocked as

    Prescription "1" *-- "1..*" PrescriptionLine : contains
    PrescriptionLine "*" --> "1" Medicine : refers to
    Prescription "*" --> "1" Branch : belongs to

    PharmacyService --> PharmacyDatabase : uses
    PharmacyApp --> PharmacyService : calls
```
