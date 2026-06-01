

import numpy as np
from sklearn.linear_model import LinearRegression
from analytics import get_monthly_expenses
from utils import format_currency, month_name


def train_and_predict(months_ahead=1):

    monthly_data = get_monthly_expenses()

    if len(monthly_data) < 2:
        return {
            "labels":      [],
            "actuals":     [],
            "prediction":  0.0,
            "next_label":  "N/A",
            "message":     "Not enough data. Add at least 2 months of expenses to enable prediction.",
            "enough_data": False,
        }

    sorted_keys = sorted(monthly_data.keys())     
    actuals     = [monthly_data[k] for k in sorted_keys]

    X = np.array(range(len(actuals))).reshape(-1, 1)
    y = np.array(actuals)

    model = LinearRegression()
    model.fit(X, y)

    next_index = np.array([[len(actuals) - 1 + months_ahead]])
    prediction = float(model.predict(next_index)[0])
    prediction = max(0.0, round(prediction, 2))   
    last_year, last_month = sorted_keys[-1]
    future_month = last_month + months_ahead
    future_year  = last_year
    while future_month > 12:
        future_month -= 12
        future_year  += 1
    next_label = f"{month_name(future_month)} {future_year}"

    labels = [f"{month_name(m)} {y}" for (y, m) in sorted_keys]

    message = (
        f"Based on your last {len(actuals)} months of data, "
        f"your predicted expense for {next_label} is "
        f"{format_currency(prediction)}."
    )

    return {
        "labels":      labels,
        "actuals":     actuals,
        "prediction":  prediction,
        "next_label":  next_label,
        "message":     message,
        "enough_data": True,
        "model_score": round(model.score(X, y), 4),
    }


def get_trend_line(labels, actuals):
    """
    Given parallel lists of labels and actuals, return the regression
    trend-line Y values (same length as actuals).
    Useful for overlaying on a line chart.
    """
    if len(actuals) < 2:
        return actuals

    X = np.array(range(len(actuals))).reshape(-1, 1)
    y = np.array(actuals)
    model = LinearRegression()
    model.fit(X, y)
    return list(model.predict(X))
