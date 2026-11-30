"""Inventory input parsers."""


def parse_quantity(value):
    """Parse a quantity string into a non-negative integer."""
    number = int(value)
    if number < 0:
        raise ValueError(f"quantity must be >= 0, got {number}")
    return number


def parse_sku(value):
    """Return a normalized SKU."""
    sku = value.strip().upper()
    if not sku:
        raise ValueError("SKU must not be empty")
    return sku


def parse_price(value):
    """Parse a price string such as "12.50" into integer cents."""
    return round(float(value) * 100)
