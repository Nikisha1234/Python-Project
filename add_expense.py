
import customtkinter as ctk
from database import insert_expense
from utils import (
    COLORS, CATEGORIES, PAYMENT_METHODS,
    validate_amount, validate_date, today_string,
)


class AddExpensePage(ctk.CTkFrame):

    def __init__(self, parent, refresh_callback=None, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kwargs)
        self.refresh_callback = refresh_callback
        self._build_ui()

    def _build_ui(self):

        title_bar = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        title_bar.pack(fill="x", padx=30, pady=(30, 0))

        ctk.CTkLabel(
            title_bar,
            text="Add New Expense",
            font=ctk.CTkFont("Segoe UI", 22, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            title_bar,
            text="Fill in the details below to record an expense",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=COLORS["text_muted"],
        ).pack(side="left", padx=(16, 0), pady=(5, 0))

        card = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_card"],
            corner_radius=16,
        )
        card.pack(fill="both", expand=True, padx=30, pady=20)

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=24, pady=20)

        row1 = ctk.CTkFrame(inner, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 4))
        row1.columnconfigure(0, weight=1)
        row1.columnconfigure(1, weight=1)

        left1 = ctk.CTkFrame(row1, fg_color="transparent")
        left1.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        ctk.CTkLabel(
            left1, text="Amount (Rs.)  *",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.amount_entry = ctk.CTkEntry(
            left1,
            placeholder_text="e.g. 1500",
            fg_color=COLORS["bg_dark"],
            border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
            placeholder_text_color=COLORS["text_muted"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=44,
        )
        self.amount_entry.pack(fill="x")

        right1 = ctk.CTkFrame(row1, fg_color="transparent")
        right1.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        ctk.CTkLabel(
            right1, text="Category  *",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.category_var = ctk.StringVar(value=CATEGORIES[0])
        ctk.CTkOptionMenu(
            right1,
            variable=self.category_var,
            values=CATEGORIES,
            fg_color=COLORS["bg_dark"],
            button_color=COLORS["accent"],
            button_hover_color=COLORS["accent_light"],
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=44,
        ).pack(fill="x")

        row2 = ctk.CTkFrame(inner, fg_color="transparent")
        row2.pack(fill="x", pady=(16, 4))
        row2.columnconfigure(0, weight=1)
        row2.columnconfigure(1, weight=1)

        left2 = ctk.CTkFrame(row2, fg_color="transparent")
        left2.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        ctk.CTkLabel(
            left2, text="Date (YYYY-MM-DD)  *",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.date_entry = ctk.CTkEntry(
            left2,
            fg_color=COLORS["bg_dark"],
            border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
            placeholder_text_color=COLORS["text_muted"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=44,
        )
        self.date_entry.insert(0, today_string())
        self.date_entry.pack(fill="x")

        right2 = ctk.CTkFrame(row2, fg_color="transparent")
        right2.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        ctk.CTkLabel(
            right2, text="Payment Method",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.payment_var = ctk.StringVar(value=PAYMENT_METHODS[0])
        ctk.CTkOptionMenu(
            right2,
            variable=self.payment_var,
            values=PAYMENT_METHODS,
            fg_color=COLORS["bg_dark"],
            button_color=COLORS["accent"],
            button_hover_color=COLORS["accent_light"],
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=44,
        ).pack(fill="x")

        row3 = ctk.CTkFrame(inner, fg_color="transparent")
        row3.pack(fill="x", pady=(16, 4))

        ctk.CTkLabel(
            row3, text="Description",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.desc_entry = ctk.CTkEntry(
            row3,
            placeholder_text="Optional — e.g. Lunch at cafe",
            fg_color=COLORS["bg_dark"],
            border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
            placeholder_text_color=COLORS["text_muted"],
            font=ctk.CTkFont("Segoe UI", 13),
            corner_radius=10,
            height=44,
        )
        self.desc_entry.pack(fill="x")

        self.feedback_label = ctk.CTkLabel(
            inner,
            text="",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["danger"],
        )
        self.feedback_label.pack(pady=(10, 0))

        btn_row = ctk.CTkFrame(inner, fg_color="transparent")
        btn_row.pack(fill="x", pady=(16, 8))
        btn_row.columnconfigure(0, weight=1)
        btn_row.columnconfigure(1, weight=1)

        ctk.CTkButton(
            btn_row,
            text="✦  Add Expense",
            command=self._submit,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_light"],
            text_color=COLORS["text_primary"],
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            corner_radius=12,
            height=48,
        ).grid(row=0, column=0, padx=(0, 8), sticky="ew")

        ctk.CTkButton(
            btn_row,
            text="↺  Clear Form",
            command=self._clear_form,
            fg_color=COLORS["bg_dark"],
            hover_color=COLORS["border"],
            text_color=COLORS["text_muted"],
            border_width=1,
            border_color=COLORS["border"],
            font=ctk.CTkFont("Segoe UI", 14),
            corner_radius=12,
            height=48,
        ).grid(row=0, column=1, padx=(8, 0), sticky="ew")

    def _submit(self):
        """Validate inputs and save expense to database."""
        raw_amount  = self.amount_entry.get().strip()
        category    = self.category_var.get()
        date_str    = self.date_entry.get().strip()
        description = self.desc_entry.get().strip()
        payment     = self.payment_var.get()

        ok, result = validate_amount(raw_amount)
        if not ok:
            self._show_feedback(result, error=True)
            return

        ok_d, result_d = validate_date(date_str)
        if not ok_d:
            self._show_feedback(result_d, error=True)
            return

        insert_expense(
            amount=result,
            category=category,
            date=result_d,
            description=description,
            payment_method=payment,
        )

        self._show_feedback("✔  Expense added successfully!", error=False)
        self._clear_form()

        if self.refresh_callback:
            self.refresh_callback()

    def _clear_form(self):
        """Reset all fields to defaults."""
        self.amount_entry.delete(0, "end")
        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, today_string())
        self.desc_entry.delete(0, "end")
        self.category_var.set(CATEGORIES[0])
        self.payment_var.set(PAYMENT_METHODS[0])

    def _show_feedback(self, message, error=True):
        """Show a success or error message that auto-clears after 4 s."""
        color = COLORS["danger"] if error else COLORS["success"]
        self.feedback_label.configure(text=message, text_color=color)
        self.after(4000, lambda: self.feedback_label.configure(text=""))
