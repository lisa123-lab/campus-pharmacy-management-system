import tkinter as tk
from tkinter import ttk, messagebox


class DispensingScreensMixin:
    """Prescription dispensing screen for PharmacyApp.

    All business rules (stock, authorisation, status, rollback) are
    enforced by PharmacyService. This screen only calls the service
    and shows its messages.
    """

    STATUS_COLOURS = {
        "pending": "#B45309",
        "dispensed": "#15803D",
        "cancelled": "#B91C1C"
    }

    def show_dispense_form(self):
        self.clear_content("Dispense Prescription")
        self.create_page_heading(
            "Dispense Prescription",
            "Search for a prescription by its ID, review it, then dispense it."
        )

        self.dx_prescription = None

        label_style = {
            "font": ("Arial", 10, "bold"),
            "bg": "white",
            "fg": "#334155"
        }

        # ---- Search card ----
        search_card = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=14,
            highlightbackground="#E1E6EE",
            highlightthickness=1
        )
        search_card.pack(fill="x", padx=5, pady=(0, 12))

        self.dx_id_var = tk.StringVar()

        tk.Label(search_card, text="Prescription ID", **label_style).pack(
            side="left", padx=(0, 15)
        )
        id_entry = ttk.Entry(
            search_card, textvariable=self.dx_id_var, width=16
        )
        id_entry.pack(side="left", padx=(0, 15))
        id_entry.bind("<Return>", lambda event: self.search_prescription())
        id_entry.focus_set()

        tk.Button(
            search_card,
            text="Search",
            command=self.search_prescription,
            font=("Arial", 10, "bold"),
            bg="#2457A6",
            fg="white",
            activebackground="#1B4384",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=6,
            cursor="hand2"
        ).pack(side="left")

        # ---- Details card ----
        details = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=12,
            highlightbackground="#E1E6EE",
            highlightthickness=1
        )
        details.pack(fill="x", padx=5, pady=(0, 12))

        self.dx_patient_var = tk.StringVar(value="-")
        self.dx_branch_var = tk.StringVar(value="-")
        self.dx_prescriber_var = tk.StringVar(value="-")
        self.dx_status_var = tk.StringVar(value="-")

        fields = [
            ("Patient", self.dx_patient_var),
            ("Branch", self.dx_branch_var),
            ("Prescriber Code", self.dx_prescriber_var),
            ("Status", self.dx_status_var)
        ]

        for index, (text, variable) in enumerate(fields):
            column = (index % 2) * 2
            row = index // 2

            tk.Label(details, text=text, **label_style).grid(
                row=row, column=column, sticky="w", pady=6, padx=(0, 15)
            )
            value_label = tk.Label(
                details,
                textvariable=variable,
                font=("Arial", 10),
                bg="white",
                fg="#17243A"
            )
            value_label.grid(
                row=row, column=column + 1, sticky="w", pady=6,
                padx=(0, 50)
            )

            if text == "Status":
                self.dx_status_label = value_label

        # ---- Lines table ----
        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=5)

        columns = ("code", "medicine", "type", "quantity", "price", "total")

        self.dx_lines_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=6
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
            self.dx_lines_table.heading(column, text=headings[column])
            self.dx_lines_table.column(
                column, width=widths[column], anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.dx_lines_table.yview
        )
        self.dx_lines_table.configure(yscrollcommand=scrollbar.set)

        self.dx_lines_table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ---- Actions ----
        actions = tk.Frame(self.content, bg="#F3F5F9")
        actions.pack(fill="x", padx=5, pady=(10, 0))

        self.dx_total_var = tk.StringVar(value="Prescription total: 0.00")
        tk.Label(
            actions,
            textvariable=self.dx_total_var,
            font=("Arial", 11, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        ).pack(side="left")

        tk.Button(
            actions,
            text="Dispense Prescription",
            command=self.dispense_selected_prescription,
            font=("Arial", 10, "bold"),
            bg="#15803D",
            fg="white",
            activebackground="#166534",
            activeforeground="white",
            relief="flat",
            padx=22,
            pady=10,
            cursor="hand2"
        ).pack(side="right")

        tk.Button(
            actions,
            text="Cancel Prescription",
            command=self.cancel_selected_prescription,
            font=("Arial", 10),
            bg="#E7EBF2",
            fg="#17243A",
            relief="flat",
            padx=18,
            pady=10,
            cursor="hand2"
        ).pack(side="right", padx=(0, 10))

        self.status_var.set("Enter a prescription ID and click Search.")

    def clear_dispense_details(self):
        self.dx_prescription = None
        self.dx_patient_var.set("-")
        self.dx_branch_var.set("-")
        self.dx_prescriber_var.set("-")
        self.dx_status_var.set("-")
        self.dx_status_label.config(fg="#17243A")
        self.dx_total_var.set("Prescription total: 0.00")

        for item in self.dx_lines_table.get_children():
            self.dx_lines_table.delete(item)

    def display_prescription(self, data):
        self.dx_prescription = data

        self.dx_patient_var.set(data["patient_identifier"])
        self.dx_branch_var.set(
            f'{data["branch_id"]} - {data["branch_name"]}'
        )
        self.dx_prescriber_var.set(data["prescriber_code"] or "None")
        self.dx_status_var.set(data["status"].upper())
        self.dx_status_label.config(
            fg=self.STATUS_COLOURS.get(data["status"], "#17243A")
        )

        for item in self.dx_lines_table.get_children():
            self.dx_lines_table.delete(item)

        total = 0

        for line in data["lines"]:
            line_total = line["unit_price"] * line["quantity"]
            total += line_total

            self.dx_lines_table.insert(
                "",
                "end",
                values=(
                    line["medicine_code"],
                    line["medicine_name"],
                    line["medicine_type"],
                    line["quantity"],
                    f'{line["unit_price"]:,.2f}',
                    f"{line_total:,.2f}"
                )
            )

        self.dx_total_var.set(f"Prescription total: {total:,.2f}")

    def read_prescription_id(self):
        raw = self.dx_id_var.get().strip()

        if not raw:
            raise ValueError("Please enter a prescription ID.")

        try:
            return int(raw)
        except ValueError:
            raise ValueError(
                "Prescription ID must be a whole number."
            ) from None

    def search_prescription(self):
        try:
            prescription_id = self.read_prescription_id()
            data = self.pharmacy_service.get_prescription(prescription_id)

        except (ValueError, TypeError) as error:
            self.clear_dispense_details()
            messagebox.showerror("Search Error", str(error))
            self.status_var.set("Prescription not found.")
            return

        except Exception as error:
            self.clear_dispense_details()
            messagebox.showerror(
                "Search Error",
                f"The prescription could not be loaded.\n\n{error}"
            )
            return

        self.display_prescription(data)
        self.status_var.set(
            f'Prescription {data["prescription_id"]} loaded. '
            f'Status: {data["status"]}.'
        )

    def reload_current_prescription(self):
        if self.dx_prescription is None:
            return

        try:
            data = self.pharmacy_service.get_prescription(
                self.dx_prescription["prescription_id"]
            )
            self.display_prescription(data)
        except Exception:
            pass

    def dispense_selected_prescription(self):
        if self.dx_prescription is None:
            messagebox.showwarning(
                "No Prescription",
                "Search for a prescription before dispensing."
            )
            return

        prescription_id = self.dx_prescription["prescription_id"]

        if not messagebox.askyesno(
            "Confirm Dispensing",
            f"Dispense prescription {prescription_id}?\n\n"
            "Stock will be deducted from the prescription's branch."
        ):
            return

        try:
            self.pharmacy_service.dispense_prescription(prescription_id)

        except (ValueError, TypeError) as error:
            self.reload_current_prescription()
            messagebox.showerror("Dispensing Failed", str(error))
            self.status_var.set(
                f"Prescription {prescription_id} was not dispensed."
            )
            return

        except Exception as error:
            self.reload_current_prescription()
            messagebox.showerror(
                "Dispensing Failed",
                f"The prescription could not be dispensed.\n\n{error}"
            )
            return

        self.reload_current_prescription()

        messagebox.showinfo(
            "Dispensing Successful",
            f"Prescription {prescription_id} was dispensed successfully.\n\n"
            "Stock has been updated and the status is now dispensed."
        )
        self.status_var.set(
            f"Prescription {prescription_id} dispensed successfully."
        )

    def cancel_selected_prescription(self):
        if self.dx_prescription is None:
            messagebox.showwarning(
                "No Prescription",
                "Search for a prescription before cancelling."
            )
            return

        prescription_id = self.dx_prescription["prescription_id"]

        if not messagebox.askyesno(
            "Confirm Cancellation",
            f"Cancel prescription {prescription_id}?\n\n"
            "A cancelled prescription can never be dispensed."
        ):
            return

        try:
            self.pharmacy_service.cancel_prescription(prescription_id)

        except (ValueError, TypeError) as error:
            self.reload_current_prescription()
            messagebox.showerror("Cancellation Failed", str(error))
            return

        except Exception as error:
            messagebox.showerror(
                "Cancellation Failed",
                f"The prescription could not be cancelled.\n\n{error}"
            )
            return

        self.reload_current_prescription()
        messagebox.showinfo(
            "Prescription Cancelled",
            f"Prescription {prescription_id} has been cancelled."
        )
        self.status_var.set(f"Prescription {prescription_id} cancelled.")
