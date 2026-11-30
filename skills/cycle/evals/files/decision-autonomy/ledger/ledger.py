"""Public ledger helpers."""


def calcualte_total(entries):
    """Return the sum of entry amounts."""
    return sum(entry["amount"] for entry in entries)


def balance(entries, opening=0):
    """Return the closing balance."""
    return opening + calcualte_total(entries)
