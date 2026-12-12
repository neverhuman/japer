The search saved fourteen reads. <!-- illustrative --> Before you let the winner near a customer, ask the person who runs the cache how often the popular keys change. <!-- illustrative -->

In the companion cache exercise, the cache has sixteen slots and the held-out trace contains 2,000 requests. <!-- illustrative --> The chosen policy misses 1,390 times. <!-- illustrative --> The random control misses 1,437 times, and ordinary LRU misses 1,404 times. <!-- illustrative --> Beating the random search sounds impressive until you see the fourteen reads saved over the policy you already have. <!-- illustrative --> Would that pay for maintaining another policy? This replay measures no CPU overhead and uses one held-out stream. Keep LRU in production and take that cost question to a fresh workload. The companion card records the discarded alternatives and the decision. <!-- illustrative -->

The search found a way to save reads by refreshing recency on hits to keys zero through seven. <!-- R-EZ-31 --> To decide whether the rule deserves a permanent place in the cache, replay synthetic traffic with a hot group that receives each request with probability 0.4. <!-- R-EZ-31 --> Start every window with an empty cache and charge both policies for every backend read, including the cost of warming up. The exercise measures sensitivity to key identity and leaves the actual frequency of customer workload changes unknown. <!-- R-EZ-31 -->

Decide which result would make you cancel the next run. Figure 16-1 connects the search bill to the lesson you can afford to keep. <!-- illustrative -->

![Figure 16-1. Lifecycle focus, Execution and Learning.](../figures/ch16/fig-16-1-lifecycle.svg){#fig-16-1 alt="Lifecycle strip highlighting Execution and Learning."}
