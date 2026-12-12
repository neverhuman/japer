## A Null Worth Printing {#sec-16-5}

A *held negative result*{.def} records why the incumbent survived a search. Distinguish uncertainty about a possible gain from a tie forced by the workload.

### A Stream Without a Second Visit {#sec-16-5-1}

Run `trials.py` in the cache directory and predict the first hit on a stream of unique keys. Every policy misses all 2,000 requests because no key ever returns. <!-- illustrative --> Keeping the incumbent saves you the cost of maintaining a rule that cannot help this workload. Archive the tie alongside the winning campaigns to avoid the *file drawer problem*{.def}, the bias introduced when flat results disappear [@rosenthal1979]. <!-- spine -->

### Why the Baseline Was Kept {#sec-16-5-2}

Freeze the winning rule from the opening, then rename every key by adding 64 modulo 128. <!-- R-EZ-31 --> The permutation preserves the entire pattern of repeat visits, while the fixed priority list still names yesterday’s hot keys. Run `audit-v5/campaign.py` and look for the reversal in Figure 16-4. <!-- R-EZ-31 -->

![Figure 16-4. Mean reads saved against LRU per synthetic window. Renaming the hot keys reverses the advantage.](../figures/ch16/fig-16-4-two-tracks-single-shot.svg){#fig-16-4 alt="Across 500 paired windows of 2,000 requests, a fixed priority list saves 9.484 reads on average for hot keys 0 through 7 and costs 66.584 extra reads for keys 64 through 71."}

With the original names, the winner beats LRU in 490 of 500 windows. <!-- R-EZ-31 --> After renaming it loses all 500, even though LRU makes exactly the same number of reads in every matched pair. <!-- R-EZ-31 --> Rename the priority list along with the traffic and the advantage returns.

Divide 9.484 by the sum of 9.484 and 66.584. <!-- R-EZ-31 --> At roughly one shifted window in eight the expected savings disappear under this mixture, even before maintenance. <!-- R-EZ-31 --> Keep LRU until a refresh rule detects the change using only past traffic and pays for false alarms on fresh windows. Write the condition for taking an optimization out before you put it in. <!-- index: cache withdrawal; distribution shift -->
