import assert from "node:assert/strict";
import test from "node:test";

import { bookingCard } from "../src/booking-card.js";

test("booking card links to the slug and shows the price", () => {
  const html = bookingCard({ title: "Woodworking 101", amountCents: 9000 });
  assert.equal(html, `<a href="/workshops/woodworking-101">Woodworking 101 90.00 CAD</a>`);
});
