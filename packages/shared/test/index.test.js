import assert from "node:assert/strict";
import test from "node:test";

import { money, slugify } from "../src/index.js";

test("money formats cents with two decimals", () => {
  assert.equal(money(9000), "90.00 CAD");
  assert.equal(money(8100, "USD"), "81.00 USD");
});

test("slugify lowercases and joins words", () => {
  assert.equal(slugify("  Woodworking 101!  "), "woodworking-101");
});
