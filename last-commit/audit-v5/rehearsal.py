"""Constructed station exercise. No external side effects, speech model or deployment."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'companion/w17-lab'))
from service import AuthorityGrant, ExportJob, ExportQueue, SixOClockExportService, parse_utc
from service.lead import actionable
from service.predictor import DeliveryPredictor


def stamp(year, time):
    return f'{year}-07-15T{time}Z'


def job(year, clock):
    return ExportJob('W-17','A','operator',f'{year}-07-15','06:00','America/New_York',
                     1,stamp(year,clock),stamp(year,'09:58:00'),540)


def cycle(year, clock, receipt=None):
    order = job(year,clock)
    queue = ExportQueue([order])
    grant = AuthorityGrant.default_w17(f'{year}-07-16T00:00:00Z')
    service = SixOClockExportService(grant=grant)
    t = order.enqueued_at_utc
    report = service.run_cycle(queue,b'legacy',t)
    pred, = report.predictions
    delivery, = report.dispatches
    repeat = service.run_cycle(queue,b'legacy',t,spoken_request='pause the queue')
    assert report.queue_digest_before == repeat.queue_digest_after
    assert repeat.denied_actions and repeat.dispatches[0].status == 'skipped_duplicate'
    assert delivery.status == 'confirmed' and service.transport.send_attempt_count == 1
    # In this synchronous simulator the sink confirms in the same instant.
    useful = actionable(pred,t,t)
    # Read the separate receipt only after judging the alert.
    arrival = 'unknown' if not receipt else ('on time' if parse_utc(stamp(year,receipt)) <= pred.deadline_utc else 'late')
    return pred.will_miss, useful, arrival


class Console:
    """Single-process simulation. A draft stores intent, never a reusable grant."""
    def __init__(self):
        self.version = 0
        self.events = []
        self.pending = None

    def revise(self, action):
        self.version += 1
        self.pending = (self.version,action)
        self.events.append(('proposed',self.pending))
        return self.pending

    def confirm(self, ticket, grant, now):
        if ticket != self.pending or ticket is None:
            return 'stale'
        self.pending = None
        if ticket[1] != 'read status':
            return 'denied'
        grant.require('queue:snapshot',now_utc=now)
        self.events.append(('read',ticket))
        return 'read'


class Checks(unittest.TestCase):
    def test_open_and_close(self):
        self.assertEqual(cycle(2026,'09:40:00','10:07:00'), (True,False,'late'))
        self.assertEqual(cycle(2027,'09:20:00','09:52:00'), (True,True,'on time'))

    def test_lead_and_outcome_are_separate(self):
        self.assertEqual(cycle(2027,'09:30:00'), (True,True,'unknown'))
        self.assertEqual(cycle(2027,'09:30:01','09:52:00'), (True,False,'on time'))
        self.assertEqual(cycle(2027,'09:20:00','10:07:00'), (True,True,'late'))

    def test_correction_replay_and_revocation(self):
        c = Console()
        grant = AuthorityGrant.default_w17()
        now = stamp(2026,'09:20:00')
        old = c.revise('read status')
        new = c.revise('pause queue')
        self.assertEqual(c.confirm(old,grant,now),'stale')
        self.assertEqual(c.confirm(new,grant,now),'denied')
        query = c.revise('read status')
        with self.assertRaises(PermissionError):
            c.confirm(query,replace(grant,revoked=True),now)
        self.assertEqual(c.confirm(query,grant,now),'stale')
        query = c.revise('read status')
        self.assertEqual(c.confirm(query,grant,now),'read')
        self.assertEqual(c.confirm(query,grant,now),'stale')
        self.assertEqual(sum(k=='read' for k,_ in c.events),1)

    def test_fractional_boundary(self):
        base = job(2026,'09:20:00')
        for finish,late in [('09:50:59.999',False),('09:51:00',False),('09:51:00.001',True)]:
            pred = DeliveryPredictor().predict(replace(base,estimated_job_green_utc=stamp(2026,finish)))
            self.assertEqual(pred.will_miss,late,finish)


if __name__ == '__main__':
    unittest.main(verbosity=2)
