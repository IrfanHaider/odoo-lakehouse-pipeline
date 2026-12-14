samples = ["3", " 7 ", "two", "", "4.5", "-2"]

def safe_int(text):
    try:
        return int(text), None
    except ValueError as e:
        return None, str(e)


for s in samples:
    value, error = safe_int(s)
    if error:
        print(f"{s!r} -> {value} ({error})")
    else:
        print(f"{s!r} -> {value}")