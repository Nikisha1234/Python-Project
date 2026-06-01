
import customtkinter as ctk
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ml_model import train_and_predict, get_trend_line
from utils import COLORS, format_currency


BG  = "#1A1D27"
FG  = "#FFFFFF"
MUT = "#8892A4"
ACC = "#6C63FF"
AC2 = "#FF6584"


class PredictionPage(ctk.CTkFrame):

    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kwargs)
        self._build_ui()
        self.run_prediction()

    def _build_ui(self):
        
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        header.pack(fill="x", padx=30, pady=(30, 0))
        ctk.CTkLabel(
            header,
            text="Expense Prediction",
            font=ctk.CTkFont("Segoe UI", 22, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkButton(
            header,
            text="↺  Run Prediction",
            command=self.run_prediction,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_light"],
            font=ctk.CTkFont("Segoe UI", 12),
            corner_radius=10,
            height=36,
            width=150,
        ).pack(side="right")

        self.result_card = ctk.CTkFrame(
            self, fg_color=COLORS["bg_card"], corner_radius=16
        )
        self.result_card.pack(fill="x", padx=30, pady=20)

        inner = ctk.CTkFrame(self.result_card, fg_color="transparent")
        inner.pack(fill="x", padx=24, pady=20)

        ctk.CTkLabel(
            inner,
            text="🤖  ML Predicted Expense",
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        self.predicted_value_label = ctk.CTkLabel(
            inner,
            text="—",
            font=ctk.CTkFont("Segoe UI", 36, "bold"),
            text_color=COLORS["accent"],
        )
        self.predicted_value_label.pack(anchor="w", pady=(4, 0))

        self.predicted_month_label = ctk.CTkLabel(
            inner,
            text="",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=COLORS["text_muted"],
        )
        self.predicted_month_label.pack(anchor="w")

        self.message_label = ctk.CTkLabel(
            inner,
            text="",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=COLORS["text_primary"],
            wraplength=700,
            justify="left",
        )
        self.message_label.pack(anchor="w", pady=(8, 0))

        # Model score strip
        self.score_label = ctk.CTkLabel(
            inner,
            text="",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=COLORS["text_muted"],
        )
        self.score_label.pack(anchor="w", pady=(4, 0))

        chart_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=16)
        chart_card.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        ctk.CTkLabel(
            chart_card,
            text="Historical + Predicted Expenses",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"],
        ).pack(anchor="w", padx=16, pady=(14, 0))

        self.chart_frame = ctk.CTkFrame(chart_card, fg_color=COLORS["bg_card"])
        self.chart_frame.pack(fill="both", expand=True, padx=8, pady=8)

        info = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        info.pack(fill="x", padx=30, pady=(0, 20))
        ctk.CTkLabel(
            info,
            text="ℹ️   How it works: This model uses Linear Regression (scikit-learn) trained on your "
                 "monthly expense totals. It finds the best-fit line through your data and extrapolates "
                 "it one month forward. The more months of data you add, the more accurate the prediction.",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=COLORS["text_muted"],
            wraplength=820,
            justify="left",
        ).pack(padx=16, pady=12, anchor="w")

    def run_prediction(self):
        result = train_and_predict(months_ahead=1)

        if not result["enough_data"]:
            self.predicted_value_label.configure(text="Not enough data", font=ctk.CTkFont("Segoe UI", 18))
            self.predicted_month_label.configure(text="")
            self.message_label.configure(text=result["message"])
            self.score_label.configure(text="")
            self._clear_chart()
            return

        self.predicted_value_label.configure(
            text=format_currency(result["prediction"]),
            font=ctk.CTkFont("Segoe UI", 36, "bold"),
        )
        self.predicted_month_label.configure(
            text=f"For  {result['next_label']}"
        )
        self.message_label.configure(text=result["message"])
        self.score_label.configure(
            text=f"Model R² Score: {result.get('model_score', 0):.4f}  "
                 f"(Higher = better fit; 1.0 = perfect)"
        )

        
        self._draw_prediction_chart(result)

    def _clear_chart(self):
        for w in self.chart_frame.winfo_children():
            w.destroy()

    def _draw_prediction_chart(self, result):
        self._clear_chart()

        labels  = result["labels"]
        actuals = result["actuals"]
        pred    = result["prediction"]
        next_lbl = result["next_label"]

        fig, ax = plt.subplots(figsize=(9, 3.8))
        fig.patch.set_facecolor(BG)
        ax.set_facecolor(BG)
        ax.tick_params(colors=MUT, labelsize=9)
        for spine in ax.spines.values():
            spine.set_edgecolor("#2A2D3E")
        ax.grid(axis="y", color="#2A2D3E", linewidth=0.6, alpha=0.7)
        ax.set_axisbelow(True)

        x = np.arange(len(labels))

        ax.bar(x, actuals, color=ACC, width=0.45,
               alpha=0.85, edgecolor=BG, label="Actual")

        ax.bar(len(labels), pred, color=AC2, width=0.45,
               alpha=0.95, edgecolor=BG, label="Predicted")

        if len(actuals) >= 2:
            trend = get_trend_line(labels, actuals)
            extended_x = np.append(x, len(labels))
            extended_y = np.append(trend, pred)
            ax.plot(extended_x, extended_y, color="#F9CA24",
                    linewidth=1.8, linestyle="--", label="Trend", zorder=3)

        all_labels = labels + [next_lbl]
        ax.set_xticks(range(len(all_labels)))
        ax.set_xticklabels(all_labels, rotation=30, ha="right", fontsize=8)
        ax.set_ylabel("Amount (Rs.)", color=MUT, fontsize=9)
        ax.set_title("Monthly Expenses + ML Prediction",
                     color=FG, fontsize=11, fontweight="bold", pad=10)
        ax.legend(frameon=False, labelcolor=FG, fontsize=9)

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
