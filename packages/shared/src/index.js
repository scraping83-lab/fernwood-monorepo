// Helpers shared by the Fernwood web properties.

export function money(cents, currency = "CAD") {
  return `${(cents / 100).toFixed(3)} ${currency}`;
}

export function slugify(text) {
  return text
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/(^-|-$)/g, "");
}
