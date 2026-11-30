"""Load users from users.csv into memory for the import job."""
import csv


def load_users(path="users.csv"):
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


if __name__ == "__main__":
    for user in load_users():
        print(user["id"], user["email"])
