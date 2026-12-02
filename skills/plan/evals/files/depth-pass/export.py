"""Report export (hypothetical fixture)."""
import csv
import io


def slugify(text):
    return "-".join(text.lower().split())


def export_report(report):
    """Return (filename, csv_text) for a report dict with title, columns and rows.

    Titles are optional in the editor; columns may be missing for draft reports.
    """
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    filename = slugify(report["title"]) + ".csv"
    writer.writerow(report["columns"])
    for row in report["rows"]:
        writer.writerow(row)
    return filename, buffer.getvalue()
