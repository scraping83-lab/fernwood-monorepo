import { money, slugify } from "../../shared/src/index.js";

export function bookingCard(booking) {
  return `<a href="/workshops/${slugify(booking.title)}">${booking.title} ${money(booking.amountCents)}</a>`;
}
