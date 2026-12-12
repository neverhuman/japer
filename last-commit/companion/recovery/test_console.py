from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest

from console import Console, transaction


@pytest.fixture
def station(tmp_path):
    c = Console(tmp_path)
    c.grant_until(100)
    ticket = c.propose('send warning')
    assert c.confirm(ticket)
    assert not c.confirm(ticket)
    return c, ticket


def test_restart_after_send(station, tmp_path):
    c, ticket = station

    def crash():
        raise InterruptedError

    with pytest.raises(InterruptedError):
        c.dispatch(ticket, lambda: 99, crash)
    restarted = Console(tmp_path)
    restarted.grant_until(0)
    restarted.propose('cancel')
    assert restarted.dispatch(ticket, lambda: 101) == 'delivered'
    with transaction(c.sink) as db:
        assert db.execute('SELECT * FROM receipts').fetchall() == [(ticket,)]


def test_expiry_on_restart(station, tmp_path):
    _, ticket = station
    assert Console(tmp_path).dispatch(ticket, lambda: 100) == 'denied'


def test_correction_before_dispatch(station):
    c, ticket = station
    replacement = c.propose('pause queue')
    assert c.dispatch(ticket, lambda: 99) == 'stale'
    assert c.confirm(replacement)
    assert c.dispatch(replacement, lambda: 99) == 'denied'
    with transaction(c.sink) as db:
        assert not db.execute('SELECT * FROM receipts').fetchall()


def test_revoked(station):
    c, ticket = station
    c.grant_until(0)
    assert c.dispatch(ticket, lambda: 99) == 'denied'


def test_correction_during_dispatch(station):
    c, ticket = station
    checking, correcting = Event(), Event()

    def clock():
        checking.set()
        assert correcting.wait(3)
        return 99

    def revise():
        correcting.set()
        return c.propose('cancel')

    with ThreadPoolExecutor(2) as workers:
        send = workers.submit(c.dispatch, ticket, clock)
        assert checking.wait(3)
        correction = workers.submit(revise)
        assert send.result() == 'delivered'
        assert correction.result() != ticket
    assert c.dispatch(ticket, lambda: 101) == 'delivered'
