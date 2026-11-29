import tkinter as tk
from tkinter import ttk, messagebox

from models.branch import Branch
from models.medicine import OrdinaryMedicine, ControlledMedicine
from database.db import PharmacyDatabase
from services.pharmacy_service import PharmacyService
from gui.prescription_screens import PrescriptionScreensMixin
from gui.dispensing_screens import DispensingScreensMixin
from gui.low_stock_screens import LowStockScreensMixin


class PharmacyApp(LowStockScreensMixin, DispensingScreensMixin, PrescriptionScreensMixin, tk.Tk):

    def __init__(self, pharmacy_service):
        super().__init__()

        self.pharmacy_service = pharmacy_service

        self.title("UCU Campus Pharmacy Management System")
        self.geometry("1150x720")
        self.minsize(950, 600)
        self.configure(bg="#F3F5F9")

        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        self.configure_styles()

        # Main application layout
        self.sidebar = tk.Frame(self, bg="#17243A", width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.main_area = tk.Frame(self, bg="#F3F5F9")
        self.main_area.pack(side="right", fill="both", expand=True)

        self.header = tk.Frame(self.main_area, bg="white", height=75)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.page_title = tk.Label(
            self.header,
            text="Dashboard",
            font=("Arial", 19, "bold"),
            bg="white",
            fg="#17243A"
        )
        self.page_title.pack(side="left", padx=30, pady=20)

        self.content = tk.Frame(self.main_area, bg="#F3F5F9")
        self.content.pack(fill="both", expand=True, padx=25, pady=20)

        self.status_var = tk.StringVar(value="System ready")

        self.status_bar = tk.Label(
            self.main_area,
            textvariable=self.status_var,
            anchor="w",
            bg="#E7EBF2",
            fg="#475569",
            font=("Arial", 9),
            padx=12,
            pady=8
        )
        self.status_bar.pack(side="bottom", fill="x")

        self.create_sidebar()
        self.show_dashboard()

    def configure_styles(self):
        self.style.configure(
            "TLabel",
            background="#F3F5F9",
            foreground="#17243A",
            font=("Arial", 10)
        )

        self.style.configure(
            "TEntry",
            padding=8,
            font=("Arial", 10)
        )

        self.style.configure(
            "TCombobox",
            padding=7,
            font=("Arial", 10)
        )

        self.style.configure(
            "Treeview",
            background="white",
            fieldbackground="white",
            foreground="#17243A",
            rowheight=30,
            font=("Arial", 9)
        )

        self.style.configure(
            "Treeview.Heading",
            background="#E7EBF2",
            foreground="#17243A",
            font=("Arial", 9, "bold"),
            padding=8
        )

        self.style.map(
            "Treeview",
            background=[("selected", "#DCE8F7")]
        )

    def create_sidebar(self):
        logo = tk.Label(
            self.sidebar,
            text="UCU PHARMACY",
            font=("Arial", 17, "bold"),
            bg="#17243A",
            fg="white"
        )
        logo.pack(pady=(30, 5))

        subtitle = tk.Label(
            self.sidebar,
            text="Management System",
            font=("Arial", 9),
            bg="#17243A",
            fg="#B8C4D6"
        )
        subtitle.pack(pady=(0, 35))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Register Medicine", self.show_medicine_form),
            ("Register Branch", self.show_branch_form),
            ("Receive Stock", self.show_stock_form),
            ("Create Prescription", self.show_prescription_form),
            ("Dispense Prescription", self.show_dispense_form),
            ("Low-Stock Report", self.show_low_stock_report)
        ]

        for label, command in navigation:
            button = tk.Button(
                self.sidebar,
                text=label,
                command=command,
                anchor="w",
                padx=22,
                pady=13,
                font=("Arial", 10, "bold"),
                bg="#243650",
                fg="white",
                activebackground="#365477",
                activeforeground="white",
                relief="flat",
                cursor="hand2"
            )
            button.pack(fill="x", padx=12, pady=5)

        footer = tk.Label(
            self.sidebar,
            text="CSC2105 | OOP Project",
            font=("Arial", 8),
            bg="#17243A",
            fg="#B8C4D6"
        )
        footer.pack(side="bottom", pady=20)

    def clear_content(self, title):
        for widget in self.content.winfo_children():
            widget.destroy()

        self.page_title.config(text=title)

    def create_page_heading(self, title, description):
        heading = tk.Label(
            self.content,
            text=title,
            font=("Arial", 17, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        )
        heading.pack(anchor="w", pady=(0, 5))

        description_label = tk.Label(
            self.content,
            text=description,
            font=("Arial", 10),
            bg="#F3F5F9",
            fg="#64748B"
        )
        description_label.pack(anchor="w", pady=(0, 20))

    def create_form_card(self):
        card = tk.Frame(
            self.content,
            bg="white",
            padx=30,
            pady=25,
            highlightbackground="#E1E6EE",
            highlightthickness=1
        )
        card.pack(anchor="nw", fill="x", padx=5, pady=5)
        return card

    def add_form_field(self, parent, label_text, row, variable=None):
        label = tk.Label(
            parent,
            text=label_text,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        )
        label.grid(row=row, column=0, sticky="w", pady=11, padx=(0, 25))

        if variable is None:
            variable = tk.StringVar()

        entry = ttk.Entry(
            parent,
            textvariable=variable,
            width=42
        )
        entry.grid(row=row, column=1, sticky="ew", pady=11)

        parent.grid_columnconfigure(1, weight=1)
        return variable, entry

    def create_submit_button(self, parent, text, command):
     button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 10, "bold"),
        bg="#2457A6",
        fg="white",
        activebackground="#1B4384",
        activeforeground="white",
        relief="flat",
        padx=22,
        pady=11,
        cursor="hand2"
    )

     next_row = parent.grid_size()[1]

     button.grid(
        row=next_row,
        column=1,
        sticky="w",
        pady=(22, 5)
    )

     return button

    # ---------------------------------------------------------
    # DASHBOARD
    # ---------------------------------------------------------

    def show_dashboard(self):
        self.clear_content("Dashboard")
        self.create_page_heading(
            "Dashboard",
            "Overview of the campus pharmacy inventory system."
        )

        try:
            branches = self.pharmacy_service.get_branches()
            medicines = self.pharmacy_service.get_medicines()
            low_stock = self.pharmacy_service.get_low_stock_items()
        except Exception as error:
            messagebox.showerror(
                "Dashboard Error",
                f"Could not load dashboard information.\n\n{error}"
            )
            return

        statistics = tk.Frame(self.content, bg="#F3F5F9")
        statistics.pack(fill="x", pady=(0, 20))

        cards = [
            ("Registered Branches", len(branches)),
            ("Registered Medicines", len(medicines)),
            ("Low Stock Items", len(low_stock))
        ]

        for title, value in cards:
            card = tk.Frame(
                statistics,
                bg="white",
                padx=22,
                pady=20,
                highlightbackground="#E1E6EE",
                highlightthickness=1
            )
            card.pack(side="left", fill="both", expand=True, padx=(0, 12))

            tk.Label(
                card,
                text=title,
                font=("Arial", 10),
                bg="white",
                fg="#64748B"
            ).pack(anchor="w")

            tk.Label(
                card,
                text=str(value),
                font=("Arial", 25, "bold"),
                bg="white",
                fg="#2457A6"
            ).pack(anchor="w", pady=(8, 0))

        table_heading = tk.Label(
            self.content,
            text="Low Stock Alerts",
            font=("Arial", 13, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        )
        table_heading.pack(anchor="w", pady=(10, 12))

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "branch",
            "medicine",
            "quantity",
            "reorder"
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=8
        )

        table.heading("branch", text="Branch")
        table.heading("medicine", text="Medicine")
        table.heading("quantity", text="Available Quantity")
        table.heading("reorder", text="Reorder Level")

        table.column("branch", width=180)
        table.column("medicine", width=220)
        table.column("quantity", width=150, anchor="center")
        table.column("reorder", width=130, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview
        )
        table.configure(yscrollcommand=scrollbar.set)

        table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for item in low_stock:
            table.insert(
                "",
                "end",
                values=(
                    item["branch_name"],
                    item["medicine_name"],
                    item["quantity"],
                    item["reorder_level"]
                )
            )

        if not low_stock:
            self.status_var.set("System ready | No low-stock alerts")
        else:
            self.status_var.set(
                f"System ready | {len(low_stock)} low-stock item(s) detected"
            )

    # ---------------------------------------------------------
    # MEDICINE REGISTRATION
    # ---------------------------------------------------------

    def show_medicine_form(self):
        self.clear_content("Register Medicine")
        self.create_page_heading(
            "Register Medicine",
            "Add a new ordinary or controlled medicine to the system."
        )

        card = self.create_form_card()

        self.medicine_code_var, _ = self.add_form_field(
            card, "Medicine Code", 0
        )

        self.medicine_name_var, _ = self.add_form_field(
            card, "Medicine Name", 1
        )

        self.medicine_price_var, _ = self.add_form_field(
            card, "Unit Price", 2
        )

        self.medicine_reorder_var, _ = self.add_form_field(
            card, "Reorder Level", 3
        )

        type_label = tk.Label(
            card,
            text="Medicine Type",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        )
        type_label.grid(
            row=4,
            column=0,
            sticky="w",
            pady=11,
            padx=(0, 25)
        )

        self.medicine_type_var = tk.StringVar(value="ordinary")

        type_dropdown = ttk.Combobox(
            card,
            textvariable=self.medicine_type_var,
            values=("ordinary", "controlled"),
            state="readonly",
            width=39
        )
        type_dropdown.grid(row=4, column=1, sticky="ew", pady=11)

        self.create_submit_button(
            card,
            "Register Medicine",
            self.register_medicine
        )

        self.status_var.set("Enter the medicine details to register it.")

    def register_medicine(self):
        try:
            code = self.medicine_code_var.get().strip()
            name = self.medicine_name_var.get().strip()
            price = float(self.medicine_price_var.get())
            reorder_level = int(self.medicine_reorder_var.get())
            medicine_type = self.medicine_type_var.get()

            if medicine_type == "ordinary":
                medicine = OrdinaryMedicine(
                    code, name, price, reorder_level
                )
            else:
                medicine = ControlledMedicine(
                    code, name, price, reorder_level
                )

            self.pharmacy_service.register_medicine(medicine)

            messagebox.showinfo(
                "Registration Successful",
                f"{name} has been registered successfully."
            )

            self.show_medicine_form()
            self.status_var.set(f"Medicine registered: {name}")

        except (ValueError, TypeError) as error:
            messagebox.showerror(
                "Registration Error",
                str(error)
            )
        except Exception as error:
            messagebox.showerror(
                "Registration Error",
                f"Medicine could not be registered.\n\n{error}"
            )

    # ---------------------------------------------------------
    # BRANCH REGISTRATION
    # ---------------------------------------------------------

    def show_branch_form(self):
        self.clear_content("Register Branch")
        self.create_page_heading(
            "Register Branch",
            "Add a new pharmacy branch and its location."
        )

        card = self.create_form_card()

        self.branch_id_var, _ = self.add_form_field(
            card, "Branch ID", 0
        )

        self.branch_name_var, _ = self.add_form_field(
            card, "Branch Name", 1
        )

        self.branch_location_var, _ = self.add_form_field(
            card, "Branch Location", 2
        )

        self.create_submit_button(
            card,
            "Register Branch",
            self.register_branch
        )

        self.status_var.set("Enter the branch details to register it.")

    def register_branch(self):
        try:
            branch_id = int(self.branch_id_var.get())
            branch_name = self.branch_name_var.get().strip()
            location = self.branch_location_var.get().strip()

            branch = Branch(
                branch_id,
                branch_name,
                location
            )

            self.pharmacy_service.register_branch(branch)

            messagebox.showinfo(
                "Registration Successful",
                f"Branch '{branch_name}' has been registered successfully."
            )

            self.show_branch_form()
            self.status_var.set(f"Branch registered: {branch_name}")

        except (ValueError, TypeError) as error:
            messagebox.showerror(
                "Registration Error",
                str(error)
            )
        except Exception as error:
            messagebox.showerror(
                "Registration Error",
                f"Branch could not be registered.\n\n{error}"
            )

    # ---------------------------------------------------------
    # STOCK RECEIPT AND INVENTORY
    # ---------------------------------------------------------

    def show_stock_form(self):
        self.clear_content("Receive Stock")
        self.create_page_heading(
            "Receive Stock",
            "Record a medicine delivery for a selected pharmacy branch."
        )

        card = self.create_form_card()

        branch_label = tk.Label(
            card,
            text="Select Branch",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        )
        branch_label.grid(
            row=0, column=0, sticky="w",
            pady=11, padx=(0, 25)
        )

        self.branch_selection_var = tk.StringVar()

        self.branch_dropdown = ttk.Combobox(
            card,
            textvariable=self.branch_selection_var,
            state="readonly",
            width=39
        )
        self.branch_dropdown.grid(
            row=0, column=1, sticky="ew", pady=11
        )
        self.branch_dropdown.bind(
            "<<ComboboxSelected>>",
            self.on_stock_branch_selected
        )

        medicine_label = tk.Label(
            card,
            text="Select Medicine",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        )
        medicine_label.grid(
            row=1, column=0, sticky="w",
            pady=11, padx=(0, 25)
        )

        self.medicine_selection_var = tk.StringVar()

        self.medicine_dropdown = ttk.Combobox(
            card,
            textvariable=self.medicine_selection_var,
            state="readonly",
            width=39
        )
        self.medicine_dropdown.grid(
            row=1, column=1, sticky="ew", pady=11
        )

        quantity_label = tk.Label(
            card,
            text="Quantity Received",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        )
        quantity_label.grid(
            row=2, column=0, sticky="w",
            pady=11, padx=(0, 25)
        )

        self.stock_quantity_var = tk.StringVar()

        quantity_entry = ttk.Entry(
            card,
            textvariable=self.stock_quantity_var,
            width=42
        )
        quantity_entry.grid(
            row=2, column=1, sticky="ew", pady=11
        )

        card.grid_columnconfigure(1, weight=1)

        self.branch_options = {}
        self.medicine_options = {}

        self.load_stock_form_options()

        self.create_submit_button(
            card,
            "Receive Stock",
            self.receive_stock
        )

        inventory_heading = tk.Label(
            self.content,
            text="Selected Branch Inventory",
            font=("Arial", 13, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        )
        inventory_heading.pack(anchor="w", pady=(22, 10))

        inventory_frame = tk.Frame(self.content, bg="white")
        inventory_frame.pack(fill="both", expand=True)

        columns = (
            "code",
            "medicine",
            "quantity",
            "reorder",
            "type"
        )

        self.inventory_table = ttk.Treeview(
            inventory_frame,
            columns=columns,
            show="headings",
            height=7
        )

        headings = {
            "code": "Medicine Code",
            "medicine": "Medicine Name",
            "quantity": "Available Quantity",
            "reorder": "Reorder Level",
            "type": "Medicine Type"
        }

        widths = {
            "code": 120,
            "medicine": 200,
            "quantity": 140,
            "reorder": 120,
            "type": 120
        }

        for column in columns:
            self.inventory_table.heading(
                column,
                text=headings[column]
            )
            self.inventory_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        inventory_scrollbar = ttk.Scrollbar(
            inventory_frame,
            orient="vertical",
            command=self.inventory_table.yview
        )

        self.inventory_table.configure(
            yscrollcommand=inventory_scrollbar.set
        )

        self.inventory_table.pack(
            side="left", fill="both", expand=True
        )
        inventory_scrollbar.pack(side="right", fill="y")

        self.status_var.set("Select a branch to view its inventory.")

    def load_stock_form_options(self):
        try:
            branches = self.pharmacy_service.get_branches()
            medicines = self.pharmacy_service.get_medicines()

            self.branch_options = {
                f'{branch["branch_id"]} - {branch["branch_name"]}': branch
                for branch in branches
            }

            self.medicine_options = {
                f'{medicine["medicine_code"]} - {medicine["name"]}': medicine
                for medicine in medicines
            }

            self.branch_dropdown["values"] = list(
                self.branch_options.keys()
            )

            self.medicine_dropdown["values"] = list(
                self.medicine_options.keys()
            )

            if not branches:
                self.status_var.set(
                    "Register a branch before receiving stock."
                )
            elif not medicines:
                self.status_var.set(
                    "Register a medicine before receiving stock."
                )

        except Exception as error:
            messagebox.showerror(
                "Loading Error",
                f"Could not load branches and medicines.\n\n{error}"
            )

    def on_stock_branch_selected(self, event=None):
        selected = self.branch_selection_var.get()
        branch = self.branch_options.get(selected)

        if branch is not None:
            self.refresh_inventory_table(branch["branch_id"])

    def refresh_inventory_table(self, branch_id):
        for item in self.inventory_table.get_children():
            self.inventory_table.delete(item)

        try:
            inventory = self.pharmacy_service.get_stock_for_branch(
                branch_id
            )

            for medicine in inventory:
                self.inventory_table.insert(
                    "",
                    "end",
                    values=(
                        medicine["medicine_code"],
                        medicine["medicine_name"],
                        medicine["quantity"],
                        medicine["reorder_level"],
                        medicine["medicine_type"]
                    )
                )

            self.status_var.set(
                f"Inventory loaded for branch ID {branch_id}."
            )

        except Exception as error:
            messagebox.showerror(
                "Inventory Error",
                str(error)
            )

    def receive_stock(self):
        try:
            selected_branch = self.branch_selection_var.get()
            selected_medicine = self.medicine_selection_var.get()

            branch_data = self.branch_options.get(selected_branch)
            medicine_data = self.medicine_options.get(selected_medicine)

            if branch_data is None:
                raise ValueError("Please select a registered branch.")

            if medicine_data is None:
                raise ValueError("Please select a registered medicine.")

            quantity = int(self.stock_quantity_var.get())

            branch = Branch(
                branch_data["branch_id"],
                branch_data["branch_name"],
                branch_data["location"]
            )

            if medicine_data["medicine_type"] == "controlled":
                medicine = ControlledMedicine(
                    medicine_data["medicine_code"],
                    medicine_data["name"],
                    medicine_data["unit_price"],
                    medicine_data["reorder_level"]
                )
            else:
                medicine = OrdinaryMedicine(
                    medicine_data["medicine_code"],
                    medicine_data["name"],
                    medicine_data["unit_price"],
                    medicine_data["reorder_level"]
                )

            self.pharmacy_service.receive_stock(
                branch,
                medicine,
                quantity
            )

            updated_inventory = (
                self.pharmacy_service.get_stock_for_branch(
                    branch.branch_id
                )
            )

            updated_quantity = next(
                item["quantity"]
                for item in updated_inventory
                if item["medicine_code"] == medicine.medicine_code
            )

            messagebox.showinfo(
                "Stock Received",
                (
                    f"Stock received successfully.\n\n"
                    f"Branch: {branch.branch_name}\n"
                    f"Medicine: {medicine.name}\n"
                    f"Quantity received: {quantity}\n"
                    f"Updated stock: {updated_quantity}"
                )
            )

            self.stock_quantity_var.set("")
            self.refresh_inventory_table(branch.branch_id)

            self.status_var.set(
                f"Stock updated: {medicine.name} at {branch.branch_name}"
            )

        except (ValueError, TypeError) as error:
            messagebox.showerror(
                "Stock Receipt Error",
                str(error)
            )
        except Exception as error:
            messagebox.showerror(
                "Stock Receipt Error",
                f"Stock could not be received.\n\n{error}"
            )


if __name__ == "__main__":
    database = PharmacyDatabase()
    database.create_tables()

    service = PharmacyService(database)

    application = PharmacyApp(service)
    application.mainloop()