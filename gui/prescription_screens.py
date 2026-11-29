import tkinter as tk
from tkinter import ttk, messagebox

from models.branch import Branch
from models.medicine import OrdinaryMedicine, ControlledMedicine
from models.prescription_line import PrescriptionLine


class PrescriptionScreensMixin:
    """Prescription creation screen for PharmacyApp."""

    def build_medicine_from_record(self, record):
        """Create the correct Medicine subclass from a database record."""
        if record["medicine_type"] == "controlled":
            return ControlledMedicine(
                record["medicine_code"],
                record["name"],
                record["unit_price"],
                record["reorder_level"]
            )

        return OrdinaryMedicine(
            record["medicine_code"],
            record["name"],
            record["unit_price"],
            record["reorder_level"]
        )

    def show_prescription_form(self, last_result=None):
        self.clear_content("Create Prescription")
        self.create_page_heading(
            "Create Prescription",
            "Record a prescription for a patient with one or more medicine lines."
        )

        self.prescription_lines = []
        self.rx_branch_options = {}
        self.rx_medicine_options = {}

        try:
            branches = self.pharmacy_service.get_branches()
            medicines = self.pharmacy_service.get_medicines()
        except Exception as error:
            messagebox.showerror(
                "Loading Error",
                f"Could not load branches and medicines.\n\n{error}"
            )
            return

        self.rx_branch_options = {
            f'{branch["branch_id"]} - {branch["branch_name"]}': branch
            for branch in branches
        }
        self.rx_medicine_options = {
            f'{medicine["medicine_code"]} - {medicine["name"]}': medicine
            for medicine in medicines
        }

        label_style = {
            "font": ("Arial", 10, "bold"),
            "bg": "white",
            "fg": "#334155"
        }

        # ---- Prescription details card ----
        details = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=12,
            highlightbackground="#E1E6EE",
            highlightthickness=1
        )
        details.pack(fill="x", padx=5, pady=(0, 12))

        self.rx_patient_var = tk.StringVar()
        self.rx_branch_var = tk.StringVar()
        self.rx_prescriber_var = tk.StringVar()

        tk.Label(details, text="Patient Identifier", **label_style).grid(
            row=0, column=0, sticky="w", pady=7, padx=(0, 15)
        )
        ttk.Entry(
            details, textvariable=self.rx_patient_var, width=28
        ).grid(row=0, column=1, sticky="w", pady=7)

        tk.Label(details, text="Pharmacy Branch", **label_style).grid(
            row=0, column=2, sticky="w", pady=7, padx=(30, 15)
        )
        ttk.Combobox(
            details,
            textvariable=self.rx_branch_var,
            values=list(self.rx_branch_options.keys()),
            state="readonly",
            width=28
        ).grid(row=0, column=3, sticky="w", pady=7)

        tk.Label(details, text="Prescriber Code", **label_style).grid(
            row=1, column=0, sticky="w", pady=7, padx=(0, 15)
        )
        ttk.Entry(
            details, textvariable=self.rx_prescriber_var, width=28
        ).grid(row=1, column=1, sticky="w", pady=7)

        tk.Label(
            details,
            text="Required only for controlled medicines. Use a fictional patient ID.",
            font=("Arial", 9),
            bg="white",
            fg="#64748B"
        ).grid(row=1, column=2, columnspan=2, sticky="w", pady=7, padx=(30, 0))

        # ---- Medicine lines card ----
        lines_card = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=12,
            highlightbackground="#E1E6EE",
            highlightthickness=1
        )
        lines_card.pack(fill="both", expand=True, padx=5)

        add_row = tk.Frame(lines_card, bg="white")
        add_row.pack(fill="x", pady=(0, 10))

        self.rx_medicine_var = tk.StringVar()
        self.rx_quantity_var = tk.StringVar()

        tk.Label(add_row, text="Medicine", **label_style).pack(
            side="left", padx=(0, 10)
        )
        ttk.Combobox(
            add_row,
            textvariable=self.rx_medicine_var,
            values=list(self.rx_medicine_options.keys()),
            state="readonly",
            width=32
        ).pack(side="left", padx=(0, 20))

        tk.Label(add_row, text="Quantity", **label_style).pack(
            side="left", padx=(0, 10)
        )
        ttk.Entry(
            add_row, textvariable=self.rx_quantity_var, width=8
        ).pack(side="left", padx=(0, 20))

        tk.Button(
            add_row,
            text="Add Line",
            command=self.add_prescription_line,
            font=("Arial", 10, "bold"),
            bg="#2457A6",
            fg="white",
            activebackground="#1B4384",
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2"
        ).pack(side="left")

        tk.Button(
            add_row,
            text="Remove Selected Line",
            command=self.remove_prescription_line,
            font=("Arial", 10),
            bg="#E7EBF2",
            fg="#17243A",
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2"
        ).pack(side="right")

        table_frame = tk.Frame(lines_card, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = ("code", "medicine", "type", "quantity", "price", "total")

        self.rx_lines_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=5
        )

        headings = {
            "code": "Medicine Code",
            "medicine": "Medicine Name",
            "type": "Type",
            "quantity": "Quantity",
            "price": "Unit Price",
            "total": "Line Total"
        }
        widths = {
            "code": 110,
            "medicine": 200,
            "type": 100,
            "quantity": 90,
            "price": 100,
            "total": 110
        }

        for column in columns:
            self.rx_lines_table.heading(column, text=headings[column])
            self.rx_lines_table.column(
                column, width=widths[column], anchor="center"
            )

        lines_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.rx_lines_table.yview
        )
        self.rx_lines_table.configure(yscrollcommand=lines_scrollbar.set)

        self.rx_lines_table.pack(side="left", fill="both", expand=True)
        lines_scrollbar.pack(side="right", fill="y")

        # ---- Total and action buttons ----
        actions = tk.Frame(self.content, bg="#F3F5F9")
        actions.pack(fill="x", padx=5, pady=(10, 0))

        self.rx_total_var = tk.StringVar(value="Prescription total: 0.00")
        tk.Label(
            actions,
            textvariable=self.rx_total_var,
            font=("Arial", 11, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        ).pack(side="left")

        tk.Button(
            actions,
            text="Submit Prescription",
            command=self.submit_prescription,
            font=("Arial", 10, "bold"),
            bg="#2457A6",
            fg="white",
            activebackground="#1B4384",
            activeforeground="white",
            relief="flat",
            padx=22,
            pady=10,
            cursor="hand2"
        ).pack(side="right")

        tk.Button(
            actions,
            text="Clear Form",
            command=self.show_prescription_form,
            font=("Arial", 10),
            bg="#E7EBF2",
            fg="#17243A",
            relief="flat",
            padx=18,
            pady=10,
            cursor="hand2"
        ).pack(side="right", padx=(0, 10))

        if last_result:
            tk.Label(
                self.content,
                text=last_result,
                justify="left",
                anchor="w",
                font=("Arial", 10, "bold"),
                bg="#E8F5E9",
                fg="#1B5E20",
                padx=15,
                pady=8
            ).pack(fill="x", padx=5, pady=(10, 0))

        if not branches:
            self.status_var.set("Register a branch before creating a prescription.")
        elif not medicines:
            self.status_var.set("Register a medicine before creating a prescription.")
        else:
            self.status_var.set("Enter the prescription details and add medicine lines.")

    def add_prescription_line(self):
        try:
            record = self.rx_medicine_options.get(self.rx_medicine_var.get())

            if record is None:
                raise ValueError("Please select a registered medicine.")

            try:
                quantity = int(self.rx_quantity_var.get().strip())
            except ValueError:
                raise ValueError("Quantity must be a whole number.") from None

            medicine = self.build_medicine_from_record(record)

            # PrescriptionLine rejects quantities that are zero or negative.
            line = PrescriptionLine(medicine, quantity)

            for existing in self.prescription_lines:
                if existing.medicine.medicine_code == medicine.medicine_code:
                    raise ValueError(
                        f"{medicine.name} is already on this prescription. "
                        "Remove that line first if you want to change the quantity."
                    )

            self.prescription_lines.append(line)
            self.refresh_prescription_lines_table()

            self.rx_medicine_var.set("")
            self.rx_quantity_var.set("")

        except (ValueError, TypeError) as error:
            messagebox.showerror("Add Line Error", str(error))

    def remove_prescription_line(self):
        selected = self.rx_lines_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Line Selected",
                "Select a line in the table to remove it."
            )
            return

        self.prescription_lines = [
            line for line in self.prescription_lines
            if line.medicine.medicine_code not in selected
        ]
        self.refresh_prescription_lines_table()

    def refresh_prescription_lines_table(self):
        for item in self.rx_lines_table.get_children():
            self.rx_lines_table.delete(item)

        total = 0

        for line in self.prescription_lines:
            medicine = line.medicine
            total += line.line_total

            self.rx_lines_table.insert(
                "",
                "end",
                iid=medicine.medicine_code,
                values=(
                    medicine.medicine_code,
                    medicine.name,
                    "controlled" if medicine.requires_authorisation() else "ordinary",
                    line.quantity,
                    f"{medicine.unit_price:,.2f}",
                    f"{line.line_total:,.2f}"
                )
            )

        self.rx_total_var.set(f"Prescription total: {total:,.2f}")

    def submit_prescription(self):
        try:
            patient = self.rx_patient_var.get().strip()

            if not patient:
                raise ValueError("Please enter the patient identifier.")

            branch_data = self.rx_branch_options.get(self.rx_branch_var.get())

            if branch_data is None:
                raise ValueError("Please select a pharmacy branch.")

            if not self.prescription_lines:
                raise ValueError(
                    "Add at least one medicine line before submitting."
                )

            prescriber_code = self.rx_prescriber_var.get().strip() or None

            branch = Branch(
                branch_data["branch_id"],
                branch_data["branch_name"],
                branch_data["location"]
            )

            line_count = len(self.prescription_lines)

            prescription_id = self.pharmacy_service.create_prescription(
                patient,
                branch,
                list(self.prescription_lines),
                prescriber_code
            )

            summary = (
                f"Prescription created.  ID: {prescription_id}  |  "
                f"Status: pending  |  Patient: {patient}  |  "
                f"Branch: {branch.branch_name}  |  "
                f"Lines: {line_count}"
            )

            messagebox.showinfo(
                "Prescription Created",
                (
                    f"Prescription created successfully.\n\n"
                    f"Prescription ID: {prescription_id}\n"
                    f"Status: pending\n"
                    f"Patient: {patient}\n"
                    f"Branch: {branch.branch_name}\n"
                    f"Medicine lines: {line_count}"
                )
            )

            self.show_prescription_form(last_result=summary)
            self.status_var.set(
                f"Prescription {prescription_id} created with status pending."
            )

        except (ValueError, TypeError) as error:
            messagebox.showerror("Prescription Error", str(error))
        except Exception as error:
            messagebox.showerror(
                "Prescription Error",
                f"The prescription could not be created.\n\n{error}"
            )
