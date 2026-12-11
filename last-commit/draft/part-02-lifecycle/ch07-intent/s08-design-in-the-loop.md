## Design in the Loop {#sec-7-8}

Automated checks cannot tell whether an alert makes sense to a tired operator at 06:00, so bring human inspection ahead of execution. <!-- illustrative -->

### Interface and Experience Decisions That Need a Person {#sec-7-8-1}

When a script cannot score an experience choice, a named person makes the call first and translates it into a testable clause. Schema checks verify field names rather than whether an operator grasps a late-export warning on first glance. A teammate who senses awkward wording pings a user or recalls past complaints, whereas an unattended worker samples a plausible default, wires it into handlers, and exits silently with no clarification pause. On W-17, whether a warning displays the deadline in the customer's time zone or the recipient's local zone, and whether it links straight to the export runbook, waits until a person reads sample output and rules. <!-- index: design in the loop -->

### Prototypes as Questions {#sec-7-8-2}

A useful prototype poses one narrow question whose answer locks straight onto the signed page. Ask a worker to emit three candidate warning payloads, or restate its reading of every edge rule in plain English, before writing service code. That workflow preserves the fast visual discovery praised in the case against contracts while keeping iteration ahead of irreversible wiring or cross-file churn. Skipping that sample pass lets a worker bake guessed labels across templates, logs, and unit fixtures, turning a trivial wording choice into a multi-file refactor. Inspect the mock alert before authorizing the predictor. <!-- index: prototype -->

### Taste as a Constraint {#sec-7-8-3}

Stateless sessions boot seeing only the files and clauses inside their prompt window, leaving unstated visual or editorial judgment invisible to the runtime. Taste governs execution once its owner converts it into a concrete constraint or non-goal and signs that line. Replace drifting adjectives like "clean" or "readable" with checkable limits such as an explicit UTC-offset timestamp, a bounded field count per alert, and fixed JSON keys that downstream dashboards parse. For the feature-flag cleanup, that becomes a plain non-goal forbidding any change to how flags render inside the admin screen.
