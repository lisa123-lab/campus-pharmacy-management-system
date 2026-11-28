
import tkinter as tk
from tkinter import ttk


class PharmacyApp(tk.Tk):

    def __init__(self, pharmacy_service):

        super().__init__()

        self.pharmacy_service = pharmacy_service

        # Main window configuration.
        self.title("UCU Campus Pharmacy Management System")
        self.geometry("1000x650")
        self.minsize(800, 550)

        # Configure the visual style.
        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        self.configure(bg="#F4F6F9")

        # Build the dashboard.
        self.create_dashboard()

    def create_dashboard(self):

        # Main heading.
        heading = ttk.Label(
            self,
            text="Campus Pharmacy Management System",
            font=("Arial", 22, "bold")
        )
        heading.pack(pady=(40, 10))

        # Welcome message.
        subtitle = ttk.Label(
            self,
            text="Inventory, Prescription and Dispensing Management",
            font=("Arial", 11)
        )
        subtitle.pack(pady=5)

        # Main content area.
        content_frame = ttk.Frame(self, padding=30)
        content_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=30
        )

        welcome_label = ttk.Label(
            content_frame,
            text="Welcome to the Pharmacy System",
            font=("Arial", 16, "bold")
        )
        welcome_label.pack(pady=20)

        description = ttk.Label(
            content_frame,
            text=(
                "Use this application to manage medicines, "
                "branch inventories and prescriptions."
            ),
            font=("Arial", 11),
            wraplength=650,
            justify="center"
        )
        description.pack(pady=10)

        # Application status.
        status_label = ttk.Label(
            self,
            text="System ready",
            anchor="w",
            relief="sunken",
            padding=8
        )
        status_label.pack(fill="x", side="bottom")


