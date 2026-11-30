"""Print a summary of an orders file."""
import argparse
import csv


def summarize(path):
    with open(path, newline="") as handle:
        rows = list(csv.DictReader(handle))
    total = sum(float(row["amount"]) for row in rows)
    return {"orders": len(rows), "total": round(total, 2)}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Summarize an orders CSV file.")
    parser.add_argument("path")
    args = parser.parse_args(argv)
    summary = summarize(args.path)
    print(f"Orders: {summary['orders']}")
    print(f"Total: {summary['total']:.2f}")


if __name__ == "__main__":
    main()
