import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from analytics import get_summary_stats, get_category_totals
from charts import bar_chart, line_chart
from utils import COLORS, format_currency, CATEGORY_COLORS


class AnalyticsPage(ctk.CTkFrame):

    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kwargs)
        self._build_ui()
        self.refresh()

    def _build_ui(self):
    
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        header.pack(fill="x", padx=30, pady=(30, 0))
        ctk.CTkLabel(
            header,
            text="Analytics",
            font=ctk.CTkFont("Segoe UI", 22, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkButton(
            header,
            text="↺  Refresh",
            command=self.refresh,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_light"],
            font=ctk.CTkFont("Segoe UI", 12),
            corner_radius=10,
            height=36,
            width=100,
        ).pack(side="right")

        charts_row = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        charts_row.pack(fill="both", expand=True, padx=30, pady=(16, 8))
        charts_row.columnconfigure(0, weight=1)
        charts_row.columnconfigure(1, weight=1)
        charts_row.rowconfigure(0, weight=1)

        self.bar_card = ctk.CTkFrame(
            charts_row, fg_color=COLORS["bg_card"], corner_radius=14
        )
        self.bar_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        ctk.CTkLabel(
            self.bar_card,
            text="Monthly Expenses",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 0))
        self.bar_container = ctk.CTkFrame(self.bar_card, fg_color=COLORS["bg_card"])
        self.bar_container.pack(fill="both", expand=True, padx=8, pady=8)

        self.line_card = ctk.CTkFrame(
            charts_row, fg_color=COLORS["bg_card"], corner_radius=14
        )
        self.line_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        ctk.CTkLabel(
            self.line_card,
            text="Expense Trend",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 0))
        self.line_container = ctk.CTkFrame(self.line_card, fg_color=COLORS["bg_card"])
        self.line_container.pack(fill="both", expand=True, padx=8, pady=8)

        bottom = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        bottom.pack(fill="x", padx=30, pady=(0, 20))
        bottom.columnconfigure(0, weight=1)
        bottom.columnconfigure(1, weight=1)

        self.cat_card = ctk.CTkFrame(
            bottom, fg_color=COLORS["bg_card"], corner_radius=14
        )
        self.cat_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=4)
        ctk.CTkLabel(
            self.cat_card,
            text="Category Breakdown",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 6))
        self.cat_list = ctk.CTkScrollableFrame(
            self.cat_card, fg_color="transparent", height=180
        )
        self.cat_list.pack(fill="x", padx=12, pady=(0, 12))

        self.stats_card = ctk.CTkFrame(
            bottom, fg_color=COLORS["bg_card"], corner_radius=14
        )
        self.stats_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=4)
        ctk.CTkLabel(
            self.stats_card,
            text="Summary Statistics",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 6))
        self.stats_list = ctk.CTkFrame(self.stats_card, fg_color="transparent")
        self.stats_list.pack(fill="x", padx=16, pady=(0, 16))

    def refresh(self):
        self._draw_bar_chart()
        self._draw_line_chart()
        self._draw_category_breakdown()
        self._draw_summary_stats()

    def _draw_bar_chart(self):
        for w in self.bar_container.winfo_children():
            w.destroy()
        fig, _ = bar_chart(width=5, height=3.5)
        canvas = FigureCanvasTkAgg(fig, master=self.bar_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _draw_line_chart(self):
        for w in self.line_container.winfo_children():
            w.destroy()
        fig, _ = line_chart(width=5, height=3.5)
        canvas = FigureCanvasTkAgg(fig, master=self.line_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _draw_category_breakdown(self):
        for w in self.cat_list.winfo_children():
            w.destroy()
        totals = get_category_totals()
        if not totals:
            ctk.CTkLabel(
                self.cat_list, text="No data yet.",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=COLORS["text_muted"],
            ).pack(pady=10)
            return

        grand_total = sum(totals.values()) or 1
        for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
            pct = amt / grand_total * 100
            row = ctk.CTkFrame(self.cat_list, fg_color="transparent")
            row.pack(fill="x", pady=3)

            dot_color = CATEGORY_COLORS.get(cat, COLORS["accent"])
            dot = ctk.CTkFrame(row, fg_color=dot_color, width=12, height=12,
                               corner_radius=6)
            dot.pack(side="left", padx=(0, 8))
            dot.pack_propagate(False)

            ctk.CTkLabel(
                row, text=cat,
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=COLORS["text_primary"],
                width=100, anchor="w",
            ).pack(side="left")

            ctk.CTkLabel(
                row, text=f"{pct:.1f} %",
                font=ctk.CTkFont("Segoe UI", 11),
                text_color=COLORS["text_muted"],
            ).pack(side="right", padx=(0, 8))

            ctk.CTkLabel(
                row, text=format_currency(amt),
                font=ctk.CTkFont("Segoe UI", 12, "bold"),
                text_color=COLORS["accent2"],
            ).pack(side="right")

    def _draw_summary_stats(self):
        for w in self.stats_list.winfo_children():
            w.destroy()
        stats = get_summary_stats()

        items = [
            ("Total All-Time",       format_currency(stats["total"])),
            ("This Month",           format_currency(stats["monthly"])),
            ("Average Monthly",      format_currency(stats["avg_monthly"])),
            ("Top Category",         stats["top_category"]),
            ("Spending Trend",       stats["trend"].capitalize()),
        ]

        for label, value in items:
            row = ctk.CTkFrame(self.stats_list, fg_color=COLORS["bg_dark"],
                               corner_radius=8)
            row.pack(fill="x", pady=4)

            ctk.CTkLabel(
                row, text=f"  {label}",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=COLORS["text_muted"],
                anchor="w",
            ).pack(side="left", padx=8, pady=10)

            ctk.CTkLabel(
                row, text=value,
                font=ctk.CTkFont("Segoe UI", 12, "bold"),
                text_color=COLORS["text_primary"],
            ).pack(side="right", padx=12, pady=10)
