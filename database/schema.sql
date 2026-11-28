
CREATE TABLE IF NOT EXISTS branches (
    branch_id INTEGER PRIMARY KEY AUTOINCREMENT,
    branch_name TEXT NOT NULL UNIQUE,
    location TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS medicines (
    medicine_code TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price > 0),

    reorder_level INTEGER NOT NULL
        CHECK (
            reorder_level >= 0
            AND typeof(reorder_level) = 'integer'
        ),

    medicine_type TEXT NOT NULL
        CHECK (medicine_type IN ('ordinary', 'controlled'))
);


CREATE TABLE IF NOT EXISTS stock (
    branch_id INTEGER NOT NULL,
    medicine_code TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 0 AND typeof(quantity) = 'integer'),

    PRIMARY KEY (branch_id, medicine_code),

    FOREIGN KEY (branch_id)
        REFERENCES branches(branch_id),

    FOREIGN KEY (medicine_code)
        REFERENCES medicines(medicine_code)
);

CREATE TABLE IF NOT EXISTS authorised_prescribers (
    prescriber_code TEXT PRIMARY KEY,
    prescriber_label TEXT NOT NULL,
    is_active INTEGER NOT NULL DEFAULT 1
        CHECK (is_active IN (0, 1))
);

CREATE TABLE IF NOT EXISTS prescriptions (
    prescription_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_identifier TEXT NOT NULL,
    branch_id INTEGER NOT NULL,
    prescriber_code TEXT,
    status TEXT NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'dispensed', 'cancelled')),

    FOREIGN KEY (branch_id)
        REFERENCES branches(branch_id),

    FOREIGN KEY (prescriber_code)
        REFERENCES authorised_prescribers(prescriber_code)
);

CREATE TABLE IF NOT EXISTS prescription_lines (
    line_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prescription_id INTEGER NOT NULL,
    medicine_code TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0 AND typeof(quantity) = 'integer'),

    UNIQUE (prescription_id, medicine_code),

    FOREIGN KEY (prescription_id)
        REFERENCES prescriptions(prescription_id)
        ON DELETE CASCADE,

    FOREIGN KEY (medicine_code)
        REFERENCES medicines(medicine_code)
);
