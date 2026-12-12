## Self-Play for Algorithms {#sec-17-3}

Software rarely pits two symmetric players across a board. Applying self-play to executable code splits training into two asymmetric roles governed by explicit visibility rules. <!-- index: self-play; incumbent and producer -->

### Incumbent and Producer {#sec-17-3-1}

Executable self-play pairs an *incumbent* with a *producer*. The incumbent holds the strongest admitted algorithm, such as a priority packet scheduler cleared for staging traffic. The producer reads a task specification and emits a challenger implementation targeting a frozen objective, while an isolated harness executes and scores both on matching workloads under identical resource caps. <!-- spine -->

### Information Regimes: What Each Side May See {#sec-17-3-2}

Visibility rules define the *information regime* inside training, because scoring-data leakage turns discovery into memorization. On blind traffic traces, the producer sees aggregate descriptors while burst timing stays sealed inside the evaluator. Exposing raw fixtures lets the producer memorize one-off spikes, so strict walls separate emission inputs from held-out evaluation traces. <!-- spine --> <!-- index: information regime -->

### Promotion {#sec-17-3-3}

Fixed promotion gates govern when a challenger replaces the incumbent. Candidates clear correctness checks and a pre-registered margin on sealed workloads before swapping in, keeping variance from crowning weaker code. When adversarial generators stop producing fresh edge cases, however, a producer can saturate stale suites while clearing every formal gate and regressing in production. <!-- spine -->
