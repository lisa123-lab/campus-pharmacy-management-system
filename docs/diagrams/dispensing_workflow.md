
# Prescription Dispensing Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Pharmacy staff selects a prescription]
    B --> C[Begin database transaction]
    C --> D{Does the prescription exist?}

    D -- No --> X[Reject dispensing]
    D -- Yes --> E{Is the status pending?}

    E -- No --> X
    E -- Yes --> F[Retrieve prescription medicine lines]

    F --> G{Is sufficient stock available for every medicine?}
    G -- No --> X
    G -- Yes --> H{Does the prescription contain controlled medicine?}

    H -- Yes --> I[Check prescriber code against simulated allow-list]
    I --> J{Is the prescriber authorised?}
    J -- No --> X
    J -- Yes --> K[Deduct required quantities from branch stock]

    H -- No --> K

    K --> L[Update prescription status to dispensed]
    L --> M[Commit database transaction]
    M --> N[Display successful dispensing message]
    N --> O([End])

    X --> Y[Roll back database transaction]
    Y --> Z[Display rejection reason]
    Z --> AA[Leave prescription status and stock unchanged]
    AA --> O
```
