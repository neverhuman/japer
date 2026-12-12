# Invoice text formatter
from defaults import CFG


def fmtMoney(cents, cur=None):
    sym = CFG["cur_sym"]
    d = cents // 100
    r = cents % 100
    return f"{sym}{d}.{r:02d}"


def renderInv(inv, custName):
    cur = inv.get("currency", CFG["cur"])
    p = inv["period"]
    out = [
        f"INVOICE {inv['invoice_id']}",
        f"Customer: {custName} ({inv['customer_id']})",
        f"Period: {p['start']} to {p['end']}",
    ]
    for li in inv["line_items"]:
        out.append(f"- {li['description']}: {fmtMoney(int(li['amount_cents']), cur)}")
    out.append(f"Subtotal: {fmtMoney(int(inv['subtotal_cents']), cur)}")
    out.append(f"Discounts: -{fmtMoney(int(inv['discount_cents']), cur)}")
    out.append(f"Total: {fmtMoney(int(inv['total_cents']), cur)}")
    if inv.get("anomalies"):
        out.append(f"Anomalies: {len(inv['anomalies'])}")
    return "\n".join(out)
