"""
ai_suggestions.py
-----------------
Rule-based AI suggestions generated from expense analytics.
No external AI API is used — logic is built on spending patterns.
"""

from analytics import (
    get_category_totals,
    get_average_monthly_expense,
    get_current_month_total,
    get_spending_trend,
    get_highest_spending_category,
    get_monthly_expenses,
)
from utils import format_currency


def generate_suggestions():
    """
    Analyse spending patterns and return a list of smart suggestion strings.
    Each suggestion is a human-readable tip or observation.
    """
    suggestions = []

    category_totals  = get_category_totals()
    avg_monthly      = get_average_monthly_expense()
    current_monthly  = get_current_month_total()
    trend            = get_spending_trend()
    top_category     = get_highest_spending_category()
    monthly_data     = get_monthly_expenses()

    # ── 1. Trend-based suggestion ──────────────────────────────────────────
    if trend == "increased":
        suggestions.append(
            "📈  Your expenses increased this month compared to last month. "
            "Try to review your spending habits."
        )
    elif trend == "decreased":
        suggestions.append(
            "📉  Great job! Your expenses decreased this month. Keep it up!"
        )
    else:
        suggestions.append(
            "➡️  Your spending is relatively stable this month."
        )

    # ── 2. Above-average month warning ────────────────────────────────────
    if avg_monthly > 0 and current_monthly > avg_monthly * 1.2:
        suggestions.append(
            f"⚠️  This month ({format_currency(current_monthly)}) is 20 %+ "
            f"above your average ({format_currency(avg_monthly)}). "
            "Consider cutting non-essential spending."
        )

    # ── 3. Top category observation ────────────────────────────────────────
    if top_category and top_category != "N/A":
        suggestions.append(
            f"🏷️  '{top_category}' is your highest spending category. "
            "Look for ways to reduce it."
        )

    # ── 4. Category-specific rule tips ────────────────────────────────────
    for category, total in category_totals.items():

        if category == "Shopping" and avg_monthly > 0 and total > avg_monthly * 0.3:
            suggestions.append(
                f"🛍️  You spent {format_currency(total)} on Shopping — "
                "that's over 30 % of your average monthly budget. "
                "Consider creating a shopping list before buying."
            )

        if category == "Entertainment" and avg_monthly > 0 and total > avg_monthly * 0.2:
            suggestions.append(
                f"🎬  Entertainment expenses ({format_currency(total)}) are high. "
                "Try free or low-cost alternatives for fun activities."
            )

        if category == "Food" and avg_monthly > 0 and total > avg_monthly * 0.4:
            suggestions.append(
                f"🍔  Food expenses ({format_currency(total)}) are quite high. "
                "Cooking at home more often can save significant money."
            )

        if category == "Health" and total > 0:
            suggestions.append(
                "💊  You have health-related expenses recorded. "
                "Consider getting health insurance if you haven't already."
            )

    # ── 5. Savings tip ─────────────────────────────────────────────────────
    if len(monthly_data) >= 3:
        suggestions.append(
            "💰  Pro tip: Try the 50/30/20 rule — "
            "50 % needs, 30 % wants, 20 % savings."
        )

    # ── 6. No data case ────────────────────────────────────────────────────
    if not category_totals:
        suggestions = [
            "📝  No expenses recorded yet. Start adding your expenses to "
            "get personalised AI suggestions!"
        ]

    return suggestions
