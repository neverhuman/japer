"""Single-host dispatch exercise. The only effect is a row in a local SQLite sink."""
from contextlib import closing, contextmanager
from pathlib import Path
import sqlite3
from uuid import uuid4


@contextmanager
def transaction(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        yield db


class Console:
    def __init__(self, directory):
        self.state = Path(directory) / 'control.sqlite'
        self.sink = Path(directory) / 'mailbox.sqlite'
        with transaction(self.state) as db:
            db.execute("CREATE TABLE IF NOT EXISTS grant_state (expires INTEGER NOT NULL)")
            db.execute("""CREATE TABLE IF NOT EXISTS requests (
                ticket TEXT PRIMARY KEY, action TEXT NOT NULL, status TEXT NOT NULL)""")
        with transaction(self.sink) as db:
            db.execute("CREATE TABLE IF NOT EXISTS receipts (ticket TEXT PRIMARY KEY)")

    def grant_until(self, expiry):
        with transaction(self.state) as db:
            db.execute("DELETE FROM grant_state")
            db.execute("INSERT INTO grant_state VALUES (?)", (expiry,))

    def propose(self, action):
        ticket = uuid4().hex
        with transaction(self.state) as db:
            db.execute("UPDATE requests SET status='stale' WHERE status IN ('draft','ready')")
            db.execute("INSERT INTO requests VALUES (?, ?, 'draft')", (ticket, action))
        return ticket

    def confirm(self, ticket):
        with transaction(self.state) as db:
            return db.execute("""UPDATE requests SET status='ready'
                WHERE ticket=? AND status='draft'""", (ticket,)).rowcount == 1

    def dispatch(self, ticket, clock, after_send=lambda: None):
        # Serialize revisions and revocation through the local commit decision.
        with transaction(self.state) as db:
            row = db.execute("SELECT action,status FROM requests WHERE ticket=?", (ticket,)).fetchone()
            if not row:
                return 'unknown'
            action, status = row
            with transaction(self.sink) as sink:
                if sink.execute("SELECT 1 FROM receipts WHERE ticket=?", (ticket,)).fetchone():
                    outcome = 'delivered'
                elif status != 'ready':
                    return status
                elif action != 'send warning' or not db.execute(
                        "SELECT 1 FROM grant_state WHERE expires>?", (clock(),)).fetchone():
                    outcome = 'denied'
                else:
                    sink.execute("INSERT INTO receipts VALUES (?)", (ticket,))
                    outcome = 'sent'
            if outcome == 'sent':
                after_send()  # Kill point after mailbox commit, before local acknowledgement.
                outcome = 'delivered'
            db.execute("UPDATE requests SET status=? WHERE ticket=?", (outcome, ticket))
            return outcome
