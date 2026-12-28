import csv
import pathlib
from c3_reports import order_net

VAT_FACTOR = 1.19


def export_day(schedule: dict, path: pathlib.Path) -> None:
    """Writes every order of the day and a summary block to a CSV file."""
    orders_total = 0
    net_total = 0
    gross_total = 0

    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["hour", "order_index", "items", "net", "gross"])

        for hour in sorted(schedule):
            for index, order in enumerate(schedule[hour]):
                net = order_net(order)
                gross = round(net * VAT_FACTOR, 2)  # regular customer: VAT only
                writer.writerow([hour, index, "|".join(order), f"{net:.2f}", f"{gross:.2f}"])
                orders_total += 1
                net_total += net
                gross_total += gross

        writer.writerow([])
        writer.writerow(["orders_total", orders_total])
        writer.writerow(["revenue_net", f"{net_total:.2f}"])
        writer.writerow(["revenue_gross", f"{gross_total:.2f}"])