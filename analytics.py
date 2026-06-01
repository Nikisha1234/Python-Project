"""
analytics.py
------------
Uses Pandas to analyse expense data and generate
statistical summaries & spending insights.
"""

import pandas as pd
from database import fetch_all_expenses
from utils import month_name, current_month_year


def load_dataframe():
    """
    Fetch all expenses from the database and return
    a clean Pandas DataFrame ready for analysis.
    """
    rows = fetch_all_expenses()
    if not rows:
        return pd.DataFrame(columns=["id", "amount", "category",
                                      "date", "description", "payment_method"])

    df = pd.DataFrame(rows)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    df["date"]   = pd.to_datetime(df["date"], errors="coerce")
    df["month"]  = df["date"].dt.month
    df["year"]   = df["date"].dt.year
    return df


def get_total_expenses():
    """Return the grand total of all recorded expenses."""
    df = load_dataframe()
    if df.empty:
        return 0.0
    return round(df["amount"].sum(), 2)


def get_monthly_expenses():
    """
    Return a dict mapping {(year, month): total_amount}
    sorted chronologically.
    """
    df = load_dataframe()
    if df.empty:
        return {}

    grouped = (
        df.groupby(["year", "month"])["amount"]
        .sum()
        .reset_index()
        .sort_values(["year", "month"])
    )
    result = {}
    for _, row in grouped.iterrows():
        key = (int(row["year"]), int(row["month"]))
        result[key] = round(row["amount"], 2)
    return result


def get_current_month_total():
    """Return total spending for the current calendar month."""
    df = load_dataframe()
    if df.empty:
        return 0.0
    month, year = current_month_year()
    filtered = df[(df["month"] == month) & (df["year"] == year)]
    return round(filtered["amount"].sum(), 2)


def get_category_totals():
    """Return a dict {category: total_amount} for all categories."""
    df = load_dataframe()
    if df.empty:
        return {}
    grouped = df.groupby("category")["amount"].sum().to_dict()
    return {k: round(v, 2) for k, v in grouped.items()}


def get_highest_spending_category():
    totals = get_category_totals()
    if not totals:
        return "N/A"
    return max(totals, key=totals.get)


def get_average_monthly_expense():
    monthly = get_monthly_expenses()
    if not monthly:
        return 0.0
    return round(sum(monthly.values()) / len(monthly), 2)


def get_recent_transactions(n=5):
    rows = fetch_all_expenses()   # already sorted by date DESC
    return rows[:n]


def get_spending_trend():
  
    monthly = get_monthly_expenses()
    if len(monthly) < 2:
        return "stable"

    keys   = sorted(monthly.keys())
    last   = monthly[keys[-1]]
    before = monthly[keys[-2]]

    if last > before * 1.05:
        return "increased"
    elif last < before * 0.95:
        return "decreased"
    else:
        return "stable"


def get_monthly_series_for_chart():

    monthly = get_monthly_expenses()
    if not monthly:
        return [], []

    labels = [f"{month_name(m)} {y}" for (y, m) in sorted(monthly.keys())]
    values = [monthly[k] for k in sorted(monthly.keys())]
    return labels, values


def get_summary_stats():

    return {
        "total":           get_total_expenses(),
        "monthly":         get_current_month_total(),
        "avg_monthly":     get_average_monthly_expense(),
        "top_category":    get_highest_spending_category(),
        "trend":           get_spending_trend(),
        "category_totals": get_category_totals(),
    }
