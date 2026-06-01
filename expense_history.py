
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox

from database import fetch_all_expenses, delete_expense, search_expenses, fetch_expenses_by_category
from utils import COLORS, CATEGORIES, format_currency


class ExpenseHistoryPage(ctk.CTkFrame):

    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kwargs)
        self._all_rows = []   
        self._build_ui()
        self.load_expenses()  

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        header.pack(fill="x", padx=30, pady=(30, 0))

        ctk.CTkLabel(
            header,
            text="Expense History",
            font=ctk.CTkFont("Segoe UI", 22, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(side="left")

        bar = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        bar.pack(fill="x", padx=30, pady=(16, 8))

        ctk.CTkLabel(
            bar, text="🔍",
            font=ctk.CTkFont("Segoe UI", 14),
            text_color=COLORS["text_muted"],
        ).pack(side="left", padx=(16, 4), pady=12)

        self.search_entry = ctk.CTkEntry(
            bar,
            placeholder_text="Search by description or category…",
            fg_color=COLORS["bg_dark"],
            border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
            placeholder_text_color=COLORS["text_muted"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=38,
            width=280,
        )
        self.search_entry.pack(side="left", padx=8, pady=10)
        self.search_entry.bind("<KeyRelease>", self._on_search)

        ctk.CTkLabel(
            bar, text="Filter:",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
        ).pack(side="left", padx=(20, 4))

        self.filter_var = ctk.StringVar(value="All")
        self.filter_menu = ctk.CTkOptionMenu(
            bar,
            variable=self.filter_var,
            values=["All"] + CATEGORIES,
            command=self._on_filter,
            fg_color=COLORS["bg_dark"],
            button_color=COLORS["accent"],
            button_hover_color=COLORS["accent_light"],
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=38,
            width=140,
        )
        self.filter_menu.pack(side="left", padx=8, pady=10)

        ctk.CTkButton(
            bar,
            text="↺ Refresh",
            command=self.load_expenses,
            fg_color=COLORS["border"],
            hover_color=COLORS["accent"],
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 12),
            corner_radius=10,
            height=38,
            width=100,
        ).pack(side="right", padx=16, pady=10)

        table_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        table_card.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Treeview",
            background=COLORS["bg_card"],
            fieldbackground=COLORS["bg_card"],
            foreground=COLORS["text_primary"],
            rowheight=38,
            borderwidth=0,
            font=("Segoe UI", 11),
        )
        style.configure(
            "Custom.Treeview.Heading",
            background=COLORS["bg_sidebar"],
            foreground=COLORS["text_muted"],
            relief="flat",
            font=("Segoe UI", 11, "bold"),
        )
        style.map(
            "Custom.Treeview",
            background=[("selected", COLORS["accent"])],
            foreground=[("selected", COLORS["text_primary"])],
        )

        columns = ("ID", "Date", "Category", "Amount", "Description", "Payment")
        self.tree = ttk.Treeview(
            table_card,
            columns=columns,
            show="headings",
            style="Custom.Treeview",
            selectmode="browse",
        )

        col_widths = {"ID": 50, "Date": 110, "Category": 120,
                      "Amount": 110, "Description": 260, "Payment": 110}
        for col in columns:
            self.tree.heading(col, text=col, anchor="w")
            self.tree.column(col, width=col_widths[col], anchor="w", minwidth=50)

        v_scroll = ttk.Scrollbar(table_card, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scroll.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(12, 0), pady=12)
        v_scroll.pack(side="right", fill="y", pady=12)

        bottom = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        bottom.pack(fill="x", padx=30, pady=(0, 12))

        self.row_count_label = ctk.CTkLabel(
            bottom,
            text="",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
        )
        self.row_count_label.pack(side="left")

        ctk.CTkButton(
            bottom,
            text="🗑  Delete Selected",
            command=self._delete_selected,
            fg_color=COLORS["danger"],
            hover_color="#FF6B81",
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            corner_radius=10,
            height=38,
            width=170,
        ).pack(side="right")

    def load_expenses(self, rows=None):
      
        if rows is None:
            rows = fetch_all_expenses()
        self._all_rows = rows

        for item in self.tree.get_children():
            self.tree.delete(item)

        for i, row in enumerate(rows):
            tag = "even" if i % 2 == 0 else "odd"
            self.tree.insert(
                "",
                "end",
                iid=str(row["id"]),
                values=(
                    row["id"],
                    row["date"],
                    row["category"],
                    format_currency(row["amount"]),
                    row["description"] or "—",
                    row["payment_method"] or "Cash",
                ),
                tags=(tag,),
            )

        self.tree.tag_configure("even", background=COLORS["bg_card"])
        self.tree.tag_configure("odd",  background="#20243A")

        count = len(rows)
        self.row_count_label.configure(
            text=f"{count} record{'s' if count != 1 else ''} found"
        )

    def _on_search(self, event=None):
        keyword = self.search_entry.get().strip()
        if keyword:
            results = search_expenses(keyword)
        else:
            self.filter_var.set("All")
            results = fetch_all_expenses()
        self.load_expenses(results)

    def _on_filter(self, choice):
        self.search_entry.delete(0, "end")
        if choice == "All":
            self.load_expenses()
        else:
            self.load_expenses(fetch_expenses_by_category(choice))

    def _delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a row to delete.")
            return

        expense_id = int(selected[0])
        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete expense #{expense_id}? This cannot be undone.",
        )
        if confirm:
            delete_expense(expense_id)
            self.load_expenses()
