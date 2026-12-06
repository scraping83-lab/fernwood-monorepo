import pytest

from app import book, price_for


def test_booking_reduces_seats():
    assert book(10, 4) == 6


def test_booking_a_full_workshop_fails():
    with pytest.raises(ValueError):
        book(2, 3)


def test_member_discount():
    assert price_for("member", 2) == 8100
    assert price_for("standard", 2) == 9000
