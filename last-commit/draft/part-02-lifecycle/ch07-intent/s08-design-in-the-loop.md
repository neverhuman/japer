## Design in the Loop {#sec-7-8}

Automated checks verify fields and timing without knowing whether a warning makes sense to a tired operator at 06:00, so bring human review ahead of execution. <!-- illustrative -->

### Interface and Experience Decisions That Need a Person {#sec-7-8-1}

Where scripts cannot score clarity, a named owner decides first and encodes the ruling as a checkable clause. A teammate pings a user when wording looks confusing, whereas an unattended worker picks a plausible default and wires it across templates silently. On W-17, whether alerts display the deadline in customer time or operator local time waits until a person inspects sample payloads and rules. <!-- index: design in the loop -->

### Prototypes as Questions {#sec-7-8-2}

A sharp prototype asks one narrow question whose answer locks straight onto the contract. Have a worker emit three sample alert payloads, or restate its reading of edge rules, before writing service code. That keeps fast visual discovery ahead of multi-file churn and irreversible wiring. <!-- index: prototype -->

### Taste as a Constraint {#sec-7-8-3}

Stateless sessions cannot read unwritten taste. Convert vague adjectives like "clean" or "readable" into checkable constraints: explicit UTC offsets, bounded field counts, and pinned JSON keys that dashboards parse cleanly.
