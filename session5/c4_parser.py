#c4_parser.py
import re
import pathlib
from c1_validate import is_on_menu
from c3_reports import order_net

AMOUNT_PATTERN = re.compile(r"\d+(\.\d{1,2})?")
CUSTOMERS = ["student", "staff", "regular"]


class OrderError(Exception):
    """Base error for invalid orders."""


class HourError(OrderError):
    """Raised when the hour is invalid."""


class CodeError(OrderError):
    """Raised when an item code is not on the menu."""


class PaymentError(OrderError):
    """Raised when the payment is invalid or too low."""


def parse_order(line: str) -> dict:
    """Parses one order line and returns its fields as a dictionary."""
    parts = line.split(";")
    if len(parts) != 4:
        raise OrderError(f"Expected 4 fields, got {len(parts)}")

    try:
        hour = int(parts[0])
    except ValueError:
        raise HourError(f"Hour is not a number: {parts[0]}")
    if not 9 <= hour <= 18:  # both ends included, as in the brief
        raise HourError(f"Hour out of range: {hour}")

    codes = []
    for part in parts[1].split(","):
        code = part.strip().upper()
        if not is_on_menu(code):
            raise CodeError(f"Code not on the menu: {code}")
        codes.append(code)

    customer = parts[2].strip()
    if customer not in CUSTOMERS:
        raise OrderError(f"Unknown customer type: {customer}")

    payment = parts[3].strip()
    if not payment.startswith("paid "):
        raise PaymentError(f"Payment must start with 'paid': {payment}")
    amount = payment.removeprefix("paid ").strip()
    if AMOUNT_PATTERN.fullmatch(amount) is None:
        raise PaymentError(f"Invalid amount: {amount}")
    paid = float(amount)
    subtotal = order_net(codes)
    if paid < subtotal:
        raise PaymentError(f"Paid {paid:.2f}, but the order costs {subtotal:.2f}")

    return {"hour": hour, "codes": codes, "customer": customer, "paid": paid}


def parse_file(path: pathlib.Path) -> tuple[list[dict], list[tuple[int, str]]]:
    """Parses every line of a file and returns (parsed orders, errors)."""
    parsed = []
    errors = []
    try:
        with open(path) as f:
            for number, line in enumerate(f, start=1):
                try:
                    parsed.append(parse_order(line))
                except OrderError as error:
                    errors.append((number, str(error)))
    except OSError as error:
        errors.append((0, f"Could not read file: {error}"))
    return parsed, errors
