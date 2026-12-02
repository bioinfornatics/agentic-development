"""CSV export (hypothetical fixture)."""

MAX_ROWS = 50_000


def export_rows(columns, rows):
    """Return CSV text: a header line, then one line per row."""
    out = ",".join(columns) + "\n"
    for row in rows:
        if out.count("\n") > MAX_ROWS:
            raise ValueError("report too large to export")
        out = out + ",".join(str(value) for value in row) + "\n"
    return out
