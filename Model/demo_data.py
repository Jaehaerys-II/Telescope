"""Deterministic, fictional finance records for demonstrations.

Income dates are Mondays and daily_hours covers Monday through Sunday. Consumers
persisting these records can JSON-encode the list in their repository layer.
"""

from datetime import date, timedelta


def generate_demo_data():
    """Return a fresh set of fictional records covering 2024 and 2025."""
    user_id = "demo-user"
    income = []
    expenses = []
    trips = {date(2024, 7, 8), date(2025, 8, 11)}
    end = date(2025, 12, 31)
    week = date(2024, 1, 1)
    while week <= end:
        index = len(income)
        if week in trips:
            daily_hours = [4, 3, 0, 0, 0, 0, 0]
        else:
            shifts = [7.25, 7.5, 7.75, 8.25, 8.5, 8.75]
            daily_hours = [shifts[(index + day) % len(shifts)] for day in range(5)] + [0, 0]
            daily_hours = [hours if week + timedelta(days=day) <= end else 0
                           for day, hours in enumerate(daily_hours)]
        hours = sum(daily_hours)
        gross = int(hours * 2000)
        tax = gross * 1500 // 10000
        income.append({
            "id": f"income-{index + 1:03d}", "user_id": user_id,
            "date": week.isoformat(), "hours": hours, "daily_hours": daily_hours,
            "hourly_rate_cents": 2000, "tax_rate_basis_points": 1500,
            "gross_cents": gross, "tax_cents": tax, "net_cents": gross - tax,
            "description": "Fictional weekly work",
        })
        week += timedelta(days=7)

    def add_expense(day, category, amount, description):
        expenses.append({
            "id": f"expense-{len(expenses) + 1:03d}", "user_id": user_id,
            "date": day.isoformat(), "category": category,
            "amount_cents": amount, "description": description,
        })

    for year in (2024, 2025):
        for month in range(1, 13):
            trip_month = (year, month) in {(2024, 7), (2025, 8)}
            increase = year - 2024
            add_expense(date(year, month, 1), "rent", 120000 + 5000 * increase, "Fictional rent")
            add_expense(date(year, month, 2), "subscriptions", 2500 + 200 * increase, "Fictional subscriptions")
            add_expense(date(year, month, 10), "food", 22000 + month % 4 * 1200 + (6000 if trip_month else 0), "Food and dining")
            add_expense(date(year, month, 12), "gas", 7000 + month % 3 * 900 + (4000 if trip_month else 0), "Transportation fuel")
            add_expense(date(year, month, 15), "utilities", 6000 if trip_month else 12000 + month % 4 * 500, "Home utilities")
            if trip_month:
                add_expense(date(year, month, 8 if year == 2024 else 11), "travel", 32000, "Fictional trip travel")
                add_expense(date(year, month, 9 if year == 2024 else 12), "hotel", 48000, "Fictional trip hotel")

    return {"user": {"id": user_id, "name": "Alex Example"},
            "income": income, "expenses": expenses}