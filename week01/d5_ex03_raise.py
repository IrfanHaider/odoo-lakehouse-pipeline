def check_discount(pct: float) -> float:
    if pct < 0 or pct > 50:
        raise ValueError(f"Discount percentage must be between 0 and 50, u got {pct}")
    return float(pct)


try:
    check_discount(70)
except ValueError as e:
    print("Rejected:", e)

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


samples = ["3", " 7 ", "two", "", "4.5", "-2", "0"]
for s in samples:
    try:
        result = parse_qty(s)
        print(f"{s!r} -> {result}")
    except ValueError as e:
        print(f"{s!r} -> Rejected: {e}")   