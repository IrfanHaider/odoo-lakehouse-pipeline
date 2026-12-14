def clean_text(text):
    """Strip spaces from both ends and title-case each word."""
    return text.strip().title()


def add_tax(amount,rate=0.10):
    """It calculate tax with default value of rate."""
    return round(amount * (1 + rate),2)


def format_money(amount,currency="PKR",decimals=2):
    """format money function covert amount with currency name with default PDK and uptp 2 decimals"""
    return f"{currency} {amount:,.{decimals}f}"


def group_sales(sales):
    """Group sales receive input as dictionay and return Total of amount and counts"""
    totals = {}
    counts = {}
    for sale in sales:
        customer = sale["customer"]
        amount   = float(sale["amount"]) if isinstance(sale["amount"], str) else sale["amount"]
        totals[customer] = totals.get(customer, 0) + amount
        counts[customer] = counts.get(customer, 0) + 1
    return totals, counts


def parse_amount(text)->float:
    """Converts text into currency format and then in float datatype."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("amount is missing")
    try:
        return float(stripped.replace(",", ""))
    except ValueError:
        raise ValueError(f"amount is not a number: '{stripped}'")

def parse_qty(text: str) -> int:
    stripped = text.strip()
    if not stripped:
        raise ValueError("qty is missing")
    try:
        value = int(stripped)
    except ValueError:
        raise ValueError(f"qty is not a whole number: '{stripped}'")
    if value <= 0:
        raise ValueError(f"qty must be greater than 0, got {value}")
    return value


if __name__ == "__main__":
    print(clean_text("  lahore "))
    print(parse_amount("1,250.50"))

