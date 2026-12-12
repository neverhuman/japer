## Other Maps and How They Relate {#sec-3-9}

A team can have a useful map of its automation without knowing what a validated change costs. Before borrowing a level or a metric, ask the question for which the map was made.

### Autonomy Levels; Delivery Metrics {#sec-3-9-1}

Raja Parasuraman, Thomas Sheridan, and Christopher Wickens proposed grading automation by function, from gathering information to carrying out an action, with each function at its own level [@parasuraman2000, 286]. <!-- L-17 --> In a documentation repair, the worker might find a broken example, suggest a replacement and open a change, while a person retains the release decision. That description tells a reviewer where to look for an authority boundary. A delivery measure asks another question. For instance, how quickly service returns after a change degrades it matters to the people using the service [@forsgren2018]. <!-- L-03 --> Knowing who may act and how quickly service recovers still leaves the hours of attention required to validate the change unmeasured.

Suppose a tool that used to suggest edits now opens its own pull requests. A reviewer who must read every line can still be the bottleneck for the same class of work. Measuring leverage and cost per validated outcome remains GAP-17. <!-- GAP-17 -->

### Why This Book Ladders by Bottleneck {#sec-3-9-2}

Look at the activity immediately before the longest queue of work waiting for a person. What, precisely, is the person deciding there? An unread diff and a release waiting for a signer may spend the same afternoon in a queue while requiring different remedies. An independent check might replace some diff reading. The release decision may be a responsibility the owner explicitly retains. Naming the bottleneck makes the proposed change testable. Revisit the same orders after the change and see whether the reviewer's minutes moved elsewhere in the job.

> **Try It.** Fill in the autonomy scorecard for one class of your work over the last 30 days, or use the hypothetical month in Run the Numbers. <!-- illustrative --> Count the cells you had to mark unknown. Beside each one, write what would make it known: a log you could start keeping, or a test you would have to run. <!-- index: Try It -->
