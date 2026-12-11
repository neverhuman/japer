## What Self-Play Taught {#sec-17-2}

Board games offered early evidence that repeated search compresses into neural weights. Understanding why games cooperated tells you immediately where ordinary software pushes back. <!-- index: self-play -->

### Games as the First Proof {#sec-17-2-1}

Arthur Samuel built a checkers program that improved its evaluation function by playing copies of itself [@samuel1959]. AlphaZero later trained separate neural weights for chess, shogi, and Go using one policy-and-value architecture [@silver2018]. <!-- L-63a --> During training, it ran 800 Monte Carlo tree search simulations per move, keeping tree search active during evaluation [@silver2018]. <!-- L-63a --> Even in closed games, AlphaZero paired learned intuition with active lookahead instead of acting in one forward pass, relying on exact rules to keep self-play honest. <!-- L-63a -->

### What Transferred and What Did Not {#sec-17-2-2}

Moving from chess to software breaks three helpful conditions, because games supply exact rules, perfect information, and crisp win, loss, or draw rewards. Those traits form an incorruptible judge. Contrast Go with a database backup policy balancing shifting latency targets, hardware faults, and storage caps. Every backup run reports overlapping operational metrics instead of one endgame score. Imperfect simulators still yield useful training priors under strict gating, yet live validation remains essential. <!-- spine -->
