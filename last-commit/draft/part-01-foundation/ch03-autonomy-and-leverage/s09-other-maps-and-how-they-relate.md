## Other Maps and How They Relate {#sec-3-9}

You can adopt a well-known automation taxonomy or delivery metric and still remain blind to what a validated change costs in human minutes. Before borrowing any maturity scale, ask which exact operational question that scale was built to answer.

### Autonomy Levels and Delivery Metrics {#sec-3-9-1}

Raja Parasuraman, Thomas Sheridan, and Christopher Wickens graded automation by function, from gathering information to executing an action, allowing each function to sit at a different level [@parasuraman2000, 286]. <!-- L-17 --> In a documentation repair, a worker might diagnose a broken command and open a pull request while a person keeps deployment authority, showing where control boundaries sit. Delivery metrics such as restore speed ask a separate operational question about customer recovery after degradation [@forsgren2018]. <!-- L-03 --> Neither map measures the human attention hours required to produce a validated outcome, which remains the core gap under GAP-17. <!-- GAP-17 --> When an assistant starts opening autonomous pull requests while the same reviewer still reads every line, function-level autonomy climbed without moving whole-job leverage at all.

### Why This Book Ladders by Bottleneck {#sec-3-9-2}

Find the stage immediately ahead of the longest queue waiting for human judgment. Inspect the exact decision holding that queue up. An unread diff and a release awaiting executive sign-off can sit side by side while demanding different fixes. An independent oracle can retire routine diff reading. An approval gate may instead reflect accountability your organization chooses to keep. Naming the binding bottleneck turns every investment into a testable hypothesis you can audit on the next cohort of orders.

> **Try It.** Fill in the autonomy scorecard for one class of your work over the last 30 days, or use the hypothetical month in Run the Numbers. <!-- illustrative --> Count the cells you had to mark unknown. Beside each one, write what would make it known: a log you could start keeping, or a test you would have to run. <!-- index: Try It -->
