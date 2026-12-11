## Energy and Compute {#sec-19-11}

Every open grant opens a compute meter. Security boundaries also serve as budget ceilings whenever unattended loops retry.

### The Resource Footprint of a Fleet {#sec-19-11-1}

Autonomous fleets turn unbounded grants into metered compute and energy spend under Principle 12, because failing verification or retry loops burn capacity unattended until an external cap interrupts execution. <!-- spine --> Fleet-wide energy and compute totals stay unprinted here. <!-- spine --> Pair your nightly batch worker's grant with a hard token-and-wall-clock ceiling so stuck retries halt before draining cluster quota, accepting extra telemetry and proxy enforcement overhead. <!-- illustrative -->

### Reporting It {#sec-19-11-2}

Credible resource reports fix four boundaries upfront, naming which runs, which meter, which time period, and who read the meter, because shifting one definition breaks comparison across releases. <!-- spine --> Chapter 10 works through a metric definition change, and Chapter 18 holds this book's speech-energy comparison, leaving both sets of figures in their home chapters. <!-- spine --> Unmonitored meters invite quiet grant drift as workflows accumulate retries. Because hosted APIs obscure datacenter joules, report billed tokens and compute transparently as an honest narrower boundary. <!-- index: Economics; energy; compute reporting -->
