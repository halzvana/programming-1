#c6_fx.py
import re
import requests

API_URL = "https://api.frankfurter.dev/v1/latest"
CURRENCY_PATTERN = re.compile(r"[A-Z]{3}")
_RATE_CACHE: dict[str, float] = {}


class FxError(Exception):
    """Raised when an exchange rate cannot be looked up."""


def get_rate(target: str, base: str = "EUR") -> float:
    """Returns the exchange rate from base to target."""
    if CURRENCY_PATTERN.fullmatch(target) is None:
        raise FxError(f"Invalid currency code: {target}")
    if base == "EUR" and target in _RATE_CACHE:
        return _RATE_CACHE[target]

    try:
        response = requests.get(API_URL, params={"base": base, "symbols": target}, timeout=5)
        response.raise_for_status()
        rate = float(response.json()["rates"][target])
    except requests.RequestException:
        raise FxError(f"Could not get a rate for {target}")
    except (KeyError, ValueError):
        raise FxError(f"No rate found for {target}")

    if base == "EUR":
        _RATE_CACHE[target] = rate
    return rate


def convert(amount_eur: float, target: str) -> float:
    """Converts an amount in euros to the target currency."""
    return round(amount_eur * get_rate(target), 2)


def convert_receipt(total_eur: float, currencies: list[str]) -> dict[str, float]:
    """Converts a total to several currencies and skips the ones that fail."""
    converted = {}
    for currency in currencies:
        try:
            converted[currency] = convert(total_eur, currency)
        except FxError as error:
            print(f"Warning: {error}")
    if currencies and not converted:
        raise FxError("None of the currencies could be converted")
    return converted


if __name__ == "__main__":
    print(get_rate("USD"))
    print(convert(10.0, "USD"))
    print(convert_receipt(14.67, ["USD", "GBP", "ZZZ"]))