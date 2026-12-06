from tasks import nightly_total, reminder_recipients

BOOKINGS = [
    {"start_day": 10, "reminded": False, "status": "confirmed", "amount_cents": 9000},
    {"start_day": 10, "reminded": True, "status": "confirmed", "amount_cents": 8100},
    {"start_day": 12, "reminded": False, "status": "pending", "amount_cents": 4500},
]


def test_reminders_go_only_to_unreminded_bookings():
    assert reminder_recipients(BOOKINGS, days_ahead=10, today=0) == [BOOKINGS[0]]


def test_nightly_total_counts_confirmed_only():
    assert nightly_total(BOOKINGS) == 17100
