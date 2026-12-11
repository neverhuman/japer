# Misc helper functions used by core_engine and fmt


def rHalfUp(num, den):
    if den <= 0:
        raise ValueError("bad denominator")
    if num < 0:
        return -rHalfUp(-num, den)
    q, r = divmod(num, den)
    return q + (1 if r * 2 >= den else 0)


def is_pos_int(v):
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def mkItem(cat, code, desc, qty, amt):
    return {
        "category": cat,
        "code": code,
        "description": desc,
        "quantity": qty,
        "amount_cents": amt,
    }


def addAnom(buf, code, sev, msg):
    buf.append({"code": code, "severity": sev, "message": msg})
