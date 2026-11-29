import tkinter as tk
from tkinter import ttk, messagebox


class LowStockScreensMixin:
    """Low-stock report screen for PharmacyApp.

    Uses PharmacyService.get_low_stock_items(); no SQL lives here.
    """

    def show_low_stock_report(self):
        self.clear_content("Low-Stock Report")
        self.create_page_heading(
            "Low-Stock Report",
            "Medicines whose quantity is at or below their reorder level, per branch."
        )

        top = tk.Frame(self.content, bg="#F3F5F9")
        top.pack(fill="x", padx=5, pady=(0, 10))

        self.ls_summary_var = tk.StringVar()
        self.ls_summary_label = tk.Label(
            top,
            textvariable=self.ls_summary_var,
            font=("Arial", 11, "bold"),
            bg="#F3F5F9",
            fg="#17243A"
        )
        self.ls_summary_label.pack(side="left")

        tk.Button(
            top,
            text="Refresh",
            command=self.load_low_stock_report,
            font=("Arial", 10, "bold"),
            bg="#2457A6",
            fg="white",
            activebackground="#1B4384",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=6,
            cursor="hand2"
        ).pack(side="right")

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=5)

        columns = ("branch", "code", "medicine", "quantity", "reorder", "state")

        self.ls_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        headings = {
            "branch": "Branch",
            "code": "Medicine Code",
            "medicine": "Medicine Name",
            "quantity": "Current Stock",
            "reorder": "Reorder Level",
            "state": "Status"
        }
        widths = {
            "branch": 150,
            "code": 110,
            "medicine": 210,
            "quantity": 110,
            "reorder": 110,
            "state": 120
        }

        for column in columns:
            self.ls_table.heading(column, text=headings[column])
            self.ls_table.column(column, width=widths[column], anchor="center")

        self.ls_table.tag_configure(
            "low", background="#FDECEC", foreground="#991B1B"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.ls_table.yview
        )
        self.ls_table.configure(yscrollcommand=scrollbar.set)

        self.ls_table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load_low_stock_report()

    def load_low_stock_report(self):
        try:
            items = self.pharmacy_service.get_low_stock_items()
        except Exception as error:
            messagebox.showerror(
                "Report Error",
                f"The low-stock report could not be loaded.\n\n{error}"
            )
            return

        for row in self.ls_table.get_children():
            self.ls_table.delete(row)

        for item in items:
            state = "OUT OF STOCK" if item["quantity"] == 0 else "LOW STOCK"

            self.ls_table.insert(
                "",
                "end",
                values=(
                    item["branch_name"],
                    item["medicine_code"],
                    item["medicine_name"],
                    item["quantity"],
                    item["reorder_level"],
                    state
                ),
                tags=("low",)
            )

        if items:
            self.ls_summary_var.set(
                f"{len(items)} item(s) at or below reorder level"
            )
            self.ls_summary_label.config(fg="#B91C1C")
            self.status_var.set(
                f"Low-stock report: {len(items)} item(s) need restocking."
            )
        else:
            self.ls_summary_var.set(
                "No low-stock medicines found. All stock levels are above "
                "their reorder levels."
            )
            self.ls_summary_label.config(fg="#15803D")
            self.status_var.set("Low-stock report: no items need restocking.")
