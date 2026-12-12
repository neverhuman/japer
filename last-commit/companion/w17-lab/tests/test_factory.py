from factory import audit, exercise, shadow, judge, manifest, digest


def test_faults():
    before, after = audit()
    assert [before["score"], after["score"]] == [10, 11]
    assert [row["rule_id"] for row in before["queue"]] == ["PL006"]
    assert after["queue"] == []
    assert after["owners"]["service/csv_parity.py"] == "W-17-6"
    assert exercise() == ["defer", "deny", "repair", "refresh", "accept"]


def test_refresh_and_retry():
    rows = [[358, 9, 360]]
    context = manifest("A", rows)
    proposal = dict(context=digest(context), forecast=[True])
    assert judge(context, proposal, rows, "B", 4) == "refresh"
    context = manifest("B", rows)
    proposal["context"] = digest(context)
    assert judge(context, proposal, rows, "B", 4) == "accept"
    assert judge(context, proposal, [], "B", 4) == "refresh"
    receipts = [("B", "A", "accept"), ("C", "A", "accept"),
                ("C", "B", "repair"), ("D", "B", "accept")]
    assert list(shadow("A", receipts)) == [
        ("B", "advance", "B"), ("C", "refresh", "B"),
        ("C", "hold", "B"), ("D", "advance", "D")]
