## Self-Play for Algorithms {#sec-17-3}

Software engineering rarely pits two identical players across a symmetric game board. Applying self-play to executable algorithms splits your training loop into two asymmetric roles governed by explicit visibility rules. <!-- index: self-play; incumbent and producer -->

### Incumbent and Producer {#sec-17-3-1}

Executable self-play pairs an *incumbent* with a *producer*. Your incumbent holds the strongest admitted algorithm, such as a strict-priority packet scheduler currently cleared for staging traffic. The producer inspects a task description and emits a challenger implementation aimed at beating that baseline on a frozen objective, while a separate harness executes and scores both complete rules on matching workloads under identical resource caps. <!-- spine -->

### Information Regimes: What Each Side May See {#sec-17-3-2}

Visibility rules establish the *information regime* inside training, because scoring-data leakage turns discovery into memorization. On blind traffic traces, the producer views aggregate workload descriptors while burst timing stays sealed inside the evaluator. Exposing raw fixtures invites the producer to memorize accidental spikes that occur once, so strict boundaries divide emission inputs from held-out evaluation traces. <!-- spine --> <!-- index: information regime -->

### Promotion {#sec-17-3-3}

Fixed promotion gates decide when a challenger replaces the incumbent. Candidates clear correctness checks and a pre-registered performance margin on sealed workloads before swapping in, keeping measurement noise from crowning weaker rules. Still, when adversarial generators stop supplying fresh edge cases, a producer can saturate stale test suites while clearing every formal promotion gate and regressing on live traffic. <!-- spine -->
