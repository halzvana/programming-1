#c2_loader.py
import csv
import pathlib

from c1_validate import is_on_menu


class BadCsvSchema(Exception):
    """Raised when the CSV file is missing a required column."""


def load_orders(path: pathlib.Path) -> dict[int, list[list[str]]]:
    """Loads the orders from the CSV file and returns a dictionary of hours and their orders."""
    if not path.exists():
        raise FileNotFoundError(f"Order file not found: {path}")

    orders = {}
    schedule = {}

    with open(path, newline="") as f:
        reader = csv.DictReader(f)

        for column in ["order_id", "hour", "code"]:
            if column not in (reader.fieldnames or []):
                raise BadCsvSchema(f"Missing column: {column}")

        for row in reader:
            code = row["code"]
            if not is_on_menu(code):
                print(f"Warning: line {reader.line_num}, invalid code: {code}")
                continue

            order_number = row["order_id"]
            hour = int(row["hour"])
            if order_number not in orders:
                orders[order_number] = []
                if hour not in schedule:
                    schedule[hour] = []
                schedule[hour].append(orders[order_number])
            orders[order_number].append(code.strip().upper())

    return schedule


if __name__ == "__main__":
    path = pathlib.Path(__file__).parent / "orders.csv"
    print(load_orders(path))