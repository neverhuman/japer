from trials import trial


def test_trials():
    assert trial("win") == ([(8, 410, 410, 1390), (32, 560, 560, 1437)], 1404)
    assert trial("null") == ([(1, 2000, 2000, 2000)] * 2, 2000)
    assert trial("fault") == ([(1, 1397, 603, None), (1, 1367, 633, None)], 1404)
