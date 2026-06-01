import customtkinter as ctk
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from analytics import get_summary_stats, get_recent_transactions
from charts import pie_chart, bar_chart
from ai_suggestions import generate_suggestions
from utils import COLORS, format_currency


class DashboardPage(ctk.CTkFrame):
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kwargs)
        self._build_ui()
        self.refresh()   

    def _build_ui(self):

        banner = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        banner.pack(fill="x", padx=30, pady=(30, 0))

        ctk.CTkLabel(
            banner,
            text="Smart AI Expense Tracker",
            font=ctk.CTkFont("Segoe UI", 24, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            banner,
            text="Dashboard",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=COLORS["accent"],
        ).pack(side="right")

        self.cards_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        self.cards_frame.pack(fill="x", padx=30, pady=(20, 0))

        self.stat_cards = {} 
        card_defs = [
            ("total",       "💳", "Total Expenses",    COLORS["accent"]),
            ("monthly",     "📅", "This Month",        COLORS["accent2"]),
            ("avg_monthly", "📊", "Avg Monthly",       COLORS["success"]),
            ("top_category","🏷️",  "Top Category",      COLORS["warning"]),
        ]

        for i, (key, icon, label, color) in enumerate(card_defs):
            self.cards_frame.columnconfigure(i, weight=1)
            card = self._make_stat_card(self.cards_frame, icon, label, "—", color)
            card.grid(row=0, column=i, padx=8, sticky="ew")
            self.stat_cards[key] = card

        mid = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        mid.pack(fill="both", expand=True, padx=30, pady=16)
        mid.columnconfigure(0, weight=3)
        mid.columnconfigure(1, weight=2)
        mid.rowconfigure(0, weight=1)

        chart_card = ctk.CTkFrame(mid, fg_color=COLORS["bg_card"], corner_radius=14)
        chart_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        ctk.CTkLabel(
            chart_card,
            text="Spending Breakdown",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 0))
        self.chart_container = ctk.CTkFrame(chart_card, fg_color=COLORS["bg_card"])
        self.chart_container.pack(fill="both", expand=True, padx=8, pady=8)

        tx_card = ctk.CTkFrame(mid, fg_color=COLORS["bg_card"], corner_radius=14)
        tx_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        ctk.CTkLabel(
            tx_card,
            text="Recent Transactions",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 4))
        self.tx_list_frame = ctk.CTkScrollableFrame(
            tx_card, fg_color=COLORS["bg_card"], corner_radius=0
        )
        self.tx_list_frame.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        sug_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=14)
        sug_card.pack(fill="x", padx=30, pady=(0, 20))

        ctk.CTkLabel(
            sug_card,
            text="🤖  AI Smart Suggestions",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["accent"],
        ).pack(anchor="w", padx=16, pady=(12, 4))

        self.suggestions_frame = ctk.CTkFrame(sug_card, fg_color="transparent")
        self.suggestions_frame.pack(fill="x", padx=16, pady=(0, 12))

    def _make_stat_card(self, parent, icon, label, value, accent_color):
        """Create and return a stat card frame."""
        card = ctk.CTkFrame(parent, fg_color=COLORS["bg_card"], corner_radius=14)

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(14, 4))

        ctk.CTkLabel(
            top, text=icon,
            font=ctk.CTkFont("Segoe UI", 22),
        ).pack(side="left")

        ctk.CTkLabel(
            top, text=label,
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=COLORS["text_muted"],
        ).pack(side="left", padx=8)

        val_label = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            text_color=accent_color,
        )
        val_label.pack(anchor="w", padx=16, pady=(0, 14))

        card.value_label = val_label
        return card

    def refresh(self):
        """Re-fetch data and update all dashboard elements."""
        stats = get_summary_stats()

        values = {
            "total":        format_currency(stats["total"]),
            "monthly":      format_currency(stats["monthly"]),
            "avg_monthly":  format_currency(stats["avg_monthly"]),
            "top_category": stats["top_category"],
        }
        for key, card in self.stat_cards.items():
            card.value_label.configure(text=values[key])

        trend = stats["trend"]
        trend_color = (COLORS["success"] if trend == "decreased"
                       else COLORS["danger"] if trend == "increased"
                       else COLORS["text_muted"])
        self.stat_cards["monthly"].value_label.configure(text_color=trend_color)

        self._update_chart()

        self._update_transactions()

        self._update_suggestions()

    def _update_chart(self):
        for widget in self.chart_container.winfo_children():
            widget.destroy()

        fig, _ = pie_chart(width=5, height=3.6)
        canvas = FigureCanvasTkAgg(fig, master=self.chart_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _update_transactions(self):
        for widget in self.tx_list_frame.winfo_children():
            widget.destroy()

        rows = get_recent_transactions(n=8)
        if not rows:
            ctk.CTkLabel(
                self.tx_list_frame,
                text="No transactions yet.",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=COLORS["text_muted"],
            ).pack(pady=20)
            return

        for row in rows:
            item = ctk.CTkFrame(
                self.tx_list_frame,
                fg_color=COLORS["bg_dark"],
                corner_radius=8,
            )
            item.pack(fill="x", pady=3)

            ctk.CTkLabel(
                item,
                text=f"  {row['category']}",
                font=ctk.CTkFont("Segoe UI", 12, "bold"),
                text_color=COLORS["text_primary"],
                width=110,
                anchor="w",
            ).pack(side="left", padx=(8, 0), pady=8)

            ctk.CTkLabel(
                item,
                text=row["date"],
                font=ctk.CTkFont("Segoe UI", 11),
                text_color=COLORS["text_muted"],
            ).pack(side="left", padx=4)

            ctk.CTkLabel(
                item,
                text=format_currency(row["amount"]),
                font=ctk.CTkFont("Segoe UI", 12, "bold"),
                text_color=COLORS["accent2"],
            ).pack(side="right", padx=12, pady=8)

    def _update_suggestions(self):
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()

        for suggestion in generate_suggestions():
            ctk.CTkLabel(
                self.suggestions_frame,
                text=suggestion,
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=COLORS["text_primary"],
                wraplength=800,
                justify="left",
                anchor="w",
            ).pack(anchor="w", pady=3, fill="x")
