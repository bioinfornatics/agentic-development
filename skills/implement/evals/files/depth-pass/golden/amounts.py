"""Invoice amount formatting (hypothetical fixture)."""


def format_amount(value):
    """Return the amount as text with two decimals."""
    return f"{round(value, 2):.2f}"


def export_lines(items):
    """Return 'label;amount' lines for (label, value) pairs."""
    return [f"{label};{format_amount(value)}" for label, value in items]


SAMPLE = [("consulting", 2.675), ("hosting", 1.005), ("licence", 10.0), ("support", 0.125)]

if __name__ == "__main__":
    print("\n".join(export_lines(SAMPLE)))
