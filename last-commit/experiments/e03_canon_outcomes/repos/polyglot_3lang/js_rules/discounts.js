"use strict";

const fs = require("fs");

function roundHalfUp(num, den) {
  if (den <= 0) {
    throw new Error("denominator must be positive");
  }
  if (num < 0) {
    return -roundHalfUp(-num, den);
  }
  const q = Math.floor(num / den);
  const r = num % den;
  return q + (r * 2 >= den ? 1 : 0);
}

function applyDiscounts(input) {
  const discounts = Array.isArray(input.discounts) ? input.discounts : [];
  const subCents = Number(input.subscription_cents || 0);
  const usageCents = Number(input.usage_cents || 0);
  const subtotalCents = subCents + usageCents;

  let totalDiscount = 0;
  const breakdown = [];

  for (const rule of discounts) {
    const code = String(rule.code || "DISCOUNT");
    const kind = String(rule.kind || "fixed");
    const scope = String(rule.applies_to || "all");
    const value = Number(rule.value || 0);

    let base;
    if (scope === "usage") {
      base = Math.max(0, usageCents);
    } else if (scope === "subscription") {
      base = Math.max(0, subCents);
    } else {
      base = Math.max(0, subtotalCents);
    }

    let raw = 0;
    if (kind === "percent") {
      raw = roundHalfUp(base * value, 100);
    } else if (kind === "fixed") {
      raw = Math.max(0, value);
    }

    const remainingTotal = Math.max(0, subtotalCents - totalDiscount);
    const applied = Math.min(raw, remainingTotal);
    if (applied > 0) {
      totalDiscount += applied;
      breakdown.push({ code, amount_cents: applied });
    }
  }

  return {
    discount_cents: totalDiscount,
    discount_breakdown: breakdown,
  };
}

const raw = fs.readFileSync(0, "utf8");
const payload = JSON.parse(raw);
const result = applyDiscounts(payload);
process.stdout.write(JSON.stringify(result) + "\n");
