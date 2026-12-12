## What Self-Play Taught {#sec-17-2}

Board games offered early evidence that search compresses into neural weights. Understanding why games cooperated shows immediately where production software pushes back. <!-- index: self-play -->

### Games as the First Proof {#sec-17-2-1}

Arthur Samuel built a checkers program that refined its evaluation function through self-play [@samuel1959]. AlphaZero later trained separate neural weights for chess, shogi, and Go under one policy-and-value architecture [@silver2018]. During training, it ran 800 Monte Carlo tree search simulations per move and kept tree search active during evaluation [@silver2018]. Even inside closed board games, AlphaZero paired learned priors with active lookahead rather than acting in a single forward pass, leaning on exact game rules to keep self-play honest [@silver2018].

### What Transferred and What Did Not {#sec-17-2-2}

Moving from Go to software breaks three helpful conditions: exact rules, perfect information, and clean win, loss, or draw rewards. Those properties build an incorruptible judge. Contrast Go with a database backup policy balancing shifting latency targets, hardware faults, and storage caps. Every run reports competing operational metrics rather than one terminal score. Imperfect simulators still build strong priors under strict gates, yet live verification remains mandatory. <!-- spine -->
