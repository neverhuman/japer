# The Lab: state

The Lab is constructed. It is always inside a box labeled `The Lab (constructed).`, never presented as something that happened, and never used as evidence. Its fixed facts are in `docs/02-spine.md`, "The Lab", and no chapter changes them. This file tracks where order W-17 stands after each drafted station, so the next station begins where the last one ended and never recaps it.

## Fixed facts (copied for the checker; the spine governs)

- Order **W-17**. Service date July 15, 2026. Green at 05:58, delivered 06:07, due 06:00, America/New_York.
- In UTC: warning decision at queue entry 09:40; job green 09:58; deadline 10:00; customer arrival 10:07.
- "Once" is once per tuple of `export_attempt_id`, `deadline_revision` and `subscribed_recipient`. A revision is a real change to the deadline. A new forecast, a model release, a configuration change, a replayed spoken request or a queue poll does not reset the tuple.
- Event times are stored in UTC; the contractual deadline is stated in the customer's zone.
- The queue is read-only to everything built under W-17. The service writes only its own notification ledger. A spoken request cannot widen that permission or confer deployment authority.
- When the notification sink cannot confirm a delivery, the service records the uncertainty and reconciles before retrying.
- The bytes of the legacy CSV export do not change.
- The observation window after release is fourteen nightly cycles.
- Two timelines, the engineering history of W-17 and the operator's use of the running service, joined by the digest of the deployed release.

## Stations

| Station | Chapter | What happens (book map) | Artifact | Drafted |
|---:|---:|---|---|---|
| 1 | 1 | Green at 05:58, delivered 06:07, due 06:00. Three sentences from the operator. | Annotated request | Not yet (Wave 5) |
| 2 | 2 | Walked once around the lifecycle on paper. "Once" has four meanings; the product owner fixes one. | Contract W-17 | Wave 1 |
| 3–9 | 3–9 | See `outline/00-book-map.md` | | Not yet |
| 10 | 10 | Seven leaves in the fleet: five pass at the cheapest tier, one escalates, one is declined. | Cohort record; cost-per-outcome sheet | Wave 1 |
| 11–21 | 11–21 | See `outline/00-book-map.md` | | Not yet |

## Notes for later stations

- Station 10's escalated leaf (lead, December 11, 2026): it fails its check at the cheapest tier, moves up one rung with the failed attempt on the record, and passes there. The Lab counts it under its first judgment, a non-pass at the cheapest tier. The declined leaf is never judged: the router hands it to a person. No rate is printed.
- Station 1 is not drafted. Station 2 opens on the request as the book map gives it and does not retell the incident: the incident belongs to Chapter 1.
- Station 10 is drafted before stations 3 to 9 exist. It uses only what the book map says those stations produce (the contract, the linted workplan of seven leaves, the unowned legacy queue client characterized in Chapter 6). `outline/00-book-map.md` schedules a revision of Chapter 10 in Wave 3, after the Lab reaches station 14. Re-read Station 10 then.
