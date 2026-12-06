"""Background jobs for Fernwood Studios: reminder emails and nightly totals."""


def reminder_recipients(bookings, days_ahead, today):
    """Return the bookings that start exactly `days_ahead` days from today."""
    target = today + days_ahead
    return [b for b in bookings if b["start_day"] == target and not b["reminded"]]


def nightly_total(bookings):
    """Total paid amount in cents for bookings that are confirmed."""
    return sum(b["amount_cents"] for b in bookings if b["status"] == "confirmed")
