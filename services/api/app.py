"""Booking API for Fernwood Studios' workshop bookings."""


def book(seats_available, seats_requested):
    """Return the new seat count, or raise if the workshop is full."""
    if seats_requested > seats_available:
        raise ValueError("not enough seats")
    return seats_available - seats_requested


def price_for(tier, seats):
    """Price in cents for a booking: 4500 per seat, 10% off for members."""
    per_seat = 4500
    total = per_seat * seats
    if tier == "member":
        total = int(total * 0.9)
    return total
