

import customtkinter as ctk
import tkinter as tk

from dashboard       import DashboardPage
from add_expense     import AddExpensePage
from expense_history import ExpenseHistoryPage
from analytics_page  import AnalyticsPage
from prediction_page import PredictionPage
from utils           import COLORS

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Smart AI Expense Tracker")
        self.geometry("1200x750")
        self.minsize(1000, 650)
        self.configure(fg_color=COLORS["bg_dark"])

        self.update_idletasks()
        x = (self.winfo_screenwidth()  - 1200) // 2
        y = (self.winfo_screenheight() - 750)  // 2
        self.geometry(f"1200x750+{x}+{y}")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self._build_sidebar()
        self._build_content_area()

        self._pages: dict = {}
        self._active_btn: ctk.CTkButton | None = None

        self._show_page("Dashboard")

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_sidebar"],
            width=220,
            corner_radius=0,
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        brand = ctk.CTkFrame(sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=20, pady=(28, 8))

        ctk.CTkLabel(
            brand,
            text="💸",
            font=ctk.CTkFont("Segoe UI", 28),
        ).pack(side="left")

        title_frame = ctk.CTkFrame(brand, fg_color="transparent")
        title_frame.pack(side="left", padx=10)

        ctk.CTkLabel(
            title_frame,
            text="Expense",
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Tracker",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=COLORS["accent"],
        ).pack(anchor="w")

        ctk.CTkFrame(
            sidebar, fg_color=COLORS["border"], height=1
        ).pack(fill="x", padx=16, pady=(12, 20))

        nav_items = [
            ("🏠", "Dashboard"),
            ("➕", "Add Expense"),
            ("📋", "History"),
            ("📊", "Analytics"),
            ("🔮", "Prediction"),
        ]

        self._nav_buttons: dict = {}

        for icon, label in nav_items:
            btn = ctk.CTkButton(
                sidebar,
                text=f"  {icon}   {label}",
                anchor="w",
                fg_color="transparent",
                hover_color=COLORS["border"],
                text_color=COLORS["text_muted"],
                font=ctk.CTkFont("Segoe UI", 13),
                corner_radius=10,
                height=44,
                command=lambda l=label: self._show_page(l),
            )
            btn.pack(fill="x", padx=12, pady=3)
            self._nav_buttons[label] = btn

    def _build_content_area(self):
        self.content_area = ctk.CTkFrame(
            self, fg_color=COLORS["bg_dark"], corner_radius=0
        )
        self.content_area.grid(row=0, column=1, sticky="nsew")

    def _show_page(self, page_name: str):
   

        for name, btn in self._nav_buttons.items():
            if name == page_name:
                btn.configure(
                    fg_color=COLORS["accent"],
                    text_color=COLORS["text_primary"],
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=COLORS["text_muted"],
                )
        if page_name not in self._pages:
            self._pages[page_name] = self._create_page(page_name)

        for page in self._pages.values():
            page.pack_forget()

        self._pages[page_name].pack(fill="both", expand=True)

        if page_name == "Dashboard":
            self._pages["Dashboard"].refresh()

        if page_name == "History":
            self._pages["History"].load_expenses()

        if page_name == "Analytics":
            self._pages["Analytics"].refresh()

    def _create_page(self, page_name: str) -> ctk.CTkFrame:
        if page_name == "Dashboard":
            return DashboardPage(self.content_area)

        elif page_name == "Add Expense":
            return AddExpensePage(
                self.content_area,
                refresh_callback=self._on_expense_added,
            )

        elif page_name == "History":
            return ExpenseHistoryPage(self.content_area)

        elif page_name == "Analytics":
            return AnalyticsPage(self.content_area)

        elif page_name == "Prediction":
            return PredictionPage(self.content_area)

        else:
            frame = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_dark"])
            ctk.CTkLabel(
                frame,
                text=f"{page_name}\n(Coming Soon)",
                font=ctk.CTkFont("Segoe UI", 20),
                text_color=COLORS["text_muted"],
            ).pack(expand=True)
            return frame

    def _on_expense_added(self):
     
        if "Dashboard" in self._pages:
            self._pages["Dashboard"].refresh()
        if "History" in self._pages:
            self._pages["History"].load_expenses()
        if "Analytics" in self._pages:
            self._pages["Analytics"].refresh()

        self._show_page("Dashboard")


if __name__ == "__main__":
    app = App()
    app.mainloop()
