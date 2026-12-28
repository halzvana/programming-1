from menu import MENU

def price_of(code: str) -> float:
    code = code.strip().upper()
    return MENU.get(code, {}).get("price", -1.0)

def order_total(code1, code2, code3):
    price1 = price_of(code1)
    price2 = price_of(code2)
    price3 = price_of(code3)

    if price1 < 0:
        price1 = 0
    if price2 < 0:
        price2 = 0
    if price3 < 0:
        price3 = 0

    subtotal = price1 + price2 + price3
    total = round(subtotal * 1.19,2)
    return total

if __name__ == "__main__":
    print("Welcome to Cafe Lambda!")
    code1 = input("Enter first item code:").strip()
    code2 = input("enter second item code:").strip()
    code3 = input("Enter third item code:").strip()

    if code1 != "" and price_of(code1) < 0:
        print("Unknown item code:", code1)

    if code2 != "" and price_of(code2) < 0:
        print("Unknown item code:", code2)

    if code3 != "" and price_of(code3) < 0:
        print("Unknown item code:", code3)

    total = order_total(code1, code2, code3)
    print(f"Total including VAT: {total:.2f} €")
