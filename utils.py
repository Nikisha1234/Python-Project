from datetime import datetime

COLORS = {
    "bg_dark":      "#0F1117",
    "bg_card":      "#1A1D27",
    "bg_sidebar":   "#13151F",
    "accent":       "#6C63FF",
    "accent_light": "#8B85FF",
    "accent2":      "#FF6584",
    "success":      "#43E97B",
    "warning":      "#F9CA24",
    "danger":       "#FF4757",
    "text_primary": "#FFFFFF",
    "text_muted":   "#8892A4",
    "border":       "#2A2D3E",
}

CATEGORIES = [
    "Food", "Shopping", "Transport", "Bills",
    "Entertainment", "Health", "Education", "Other"
]

PAYMENT_METHODS = ["Cash", "eSewa", "Khalti", "Internet Banking"]

# Category colors for charts 
CATEGORY_COLORS = {
    "Food":          "#FF6584",
    "Shopping":      "#6C63FF",
    "Transport":     "#43E97B",
    "Bills":         "#F9CA24",
    "Entertainment": "#FF9F43",
    "Health":        "#54A0FF",
    "Education":     "#A29BFE",
    "Other":         "#8892A4",
}

def format_currency(amount):
    try:
        return f"Rs. {float(amount):,.2f}"
    except (ValueError, TypeError):
        return "Rs. 0.00"

def today_string():
    return datetime.today().strftime("%Y-%m-%d")

def current_month_year():
    now = datetime.today()
    return now.month, now.year

def month_name(month_number):
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    try:
        return months[int(month_number) - 1]
    except (IndexError, ValueError):
        return str(month_number)

def validate_amount(value):
 
    try:
        amt = float(value)
        if amt <= 0:
            return False, "Amount must be greater than zero."
        return True, amt
    except ValueError:
        return False, "Amount must be a valid number."

def validate_date(date_str):

    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True, date_str
    except ValueError:
        return False, "Date must be in YYYY-MM-DD format."
