TAX_RATE = {
    "standard": 0.10,
    "reduced": 0.05
}

def discount_percent(qty):
    if qty < 0:
        raise ValueError("quantity cannot be negative")

    if qty >= 100:
        return 15
    if qty >= 20:
        return 10
    if qty >= 5:
        return 5

    return 0

def line_total(unit_cents, qty, tax_class="standard"):
    if tax_class not in TAX_RATE:
        raise KeyError(f"unknown tax class: {tax_class}")

    gross = unit_cents * qty 

    net =  gross - gross * discount_percent(qty) // 100

    return round(net * (1 + TAX_RATE[tax_class]))