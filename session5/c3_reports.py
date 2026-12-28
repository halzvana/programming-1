#c3_reports.py
from c2_total import price_of
import datetime
import pathlib
import json
SCHEDULE = {
    9: [["E1", "F1"], ["E2", "E2", "F2"], ["T1"]],
    10: [["E3", "F3"], ["T1"]],
    16: [["E2", "E2"]],
}
def order_net(codes:list[str]) -> float:
    """Calculates the net price of given item codes and returns the total."""
    total = 0
    for code in codes:
        total += price_of(code)
    total = round(total, 2)
    return total


def build_report(schedule: dict[int, list[list[str]]]) -> dict:
    """Builds a report of the schedule with daily and hourly totals."""
    by_hour = {}
    daytotal = 0
    orders_total = 0
    items_total = 0
    for hour, orders in schedule.items():
        items = 0
        revenue = 0
        for order in orders:
            items += len(order)
            revenue += order_net(order)
        by_hour[hour] = {"orders": len(orders), "items": items, "revenue_net": round(revenue, 2)}
        daytotal += revenue
        orders_total += len(orders)
        items_total += items
    return {
        "date": datetime.date.today().isoformat(),
        "orders_total": orders_total,
        "items_total": items_total,
        "revenue_net": round(daytotal, 2),
        "revenue_gross": round(daytotal * 1.19, 2),
        "by_hour": by_hour,
    }
def save_report(report: dict, dir_: pathlib.Path) -> pathlib.Path:
    """Saves the report as a JSON file in the specified directory."""
    dir_.mkdir(parents=True, exist_ok=True)
    filename = f"{report['date']}.json" 
    filepath = dir_ / filename
    with open(filepath, "w") as f:
        json.dump(report, f, indent=2)
    return filepath

def load_reports(dir_: pathlib.Path) -> list[dict]:
    """Loads all JSON reports from the specified directory."""
    reports = []
    for file in dir_.glob("*.json"):
        try:
            with open(file, "r") as f:
                report = json.load(f)
                reports.append(report)
        except json.JSONDecodeError:
            print(f"Error decoding JSON from {file}")
    return sorted(reports, key=lambda r: r["date"])
def aggregate(reports: list[dict]) -> dict:
    """Aggregates multiple reports into a single summary report."""
    total_orders = sum(report["orders_total"] for report in reports)
    total_items = sum(report["items_total"] for report in reports)
    revenue_net = sum(report["revenue_net"] for report in reports)
    revenue_gross = sum(report["revenue_gross"] for report in reports)
    
    return {
        "days": len(reports),
        "orders_total": total_orders,
        "items_total": total_items,
        "revenue_net": round(revenue_net, 2),
        "revenue_gross": round(revenue_gross, 2),
    }

if __name__ == "__main__":
    print(order_net(["E1", "F1"]),build_report(SCHEDULE))
    folder = pathlib.Path(__file__).parent / "reports"
    save_report(build_report(SCHEDULE), folder)
    print(load_reports(folder))
    print(aggregate(load_reports(folder)))