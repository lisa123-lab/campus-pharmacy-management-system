```mermaid
flowchart LR
    Admin["Pharmacy Administrator"]
    Staff["Pharmacy Staff"]
    Prescriber["Prescriber"]

    subgraph System["Campus Pharmacy Management System"]
        UC1(["Register Medicine"])
        UC2(["Register Branch"])
        UC3(["Receive Stock"])
        UC4(["Create Prescription"])
        UC5(["Validate Prescription"])
        UC6(["Dispense Prescription"])
        UC7(["Verify Prescriber"])
        UC8(["View Low Stock"])
        UC9(["Cancel Prescription"])
        UC10(["Maintain Prescriber Allow-list"])
    end

    Admin --- UC1
    Admin --- UC2
    Admin --- UC10

    Staff --- UC3
    Staff --- UC4
    Staff --- UC5
    Staff --- UC6
    Staff --- UC8
    Staff --- UC9

    Prescriber -. "Provides prescriber code" .-> UC7

    UC6 -. "includes" .-> UC5
    UC6 -. "includes when controlled medicine is present" .-> UC7
```
