"use strict";

const fs = require("fs");

function formatCents(cents, currency) {
  void currency;
  const dollars = Math.floor(cents / 100);
  const rem = ((cents % 100) + 100) % 100;
  return `$${dollars}.${String(rem).padStart(2, "0")}`;
}

function renderInvoice(payload) {
  const inv = payload.invoice;
  const customerName = String(payload.customer_name || inv.customer_id);
  const currency = String(inv.currency || "USD");
  const period = inv.period;

  const lines = [
    `INVOICE ${inv.invoice_id}`,
    `Customer: ${customerName} (${inv.customer_id})`,
    `Period: ${period.start} to ${period.end}`,
  ];
  for (const item of inv.line_items || []) {
    lines.push(`- ${item.description}: ${formatCents(Number(item.amount_cents), currency)}`);
  }
  lines.push(`Subtotal: ${formatCents(Number(inv.subtotal_cents), currency)}`);
  lines.push(`Discounts: -${formatCents(Number(inv.discount_cents), currency)}`);
  lines.push(`Total: ${formatCents(Number(inv.total_cents), currency)}`);
  if (Array.isArray(inv.anomalies) && inv.anomalies.length > 0) {
    lines.push(`Anomalies: ${inv.anomalies.length}`);
  }
  return { rendered_text: lines.join("\n") };
}

const raw = fs.readFileSync(0, "utf8");
const payload = JSON.parse(raw);
process.stdout.write(JSON.stringify(renderInvoice(payload)) + "\n");
