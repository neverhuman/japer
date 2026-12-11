### Which queue resolved submissions sooner?

The same 120 submissions arrived over eight simulated hours. Each executed gate cost four simulated minutes. The speculative queue could check four candidates concurrently. All three strategies merged 108 submissions, rejected six at conflicts and rejected six at failed tests. The comparison includes every submission. <!-- E-10 -->

| Strategy | Gates run | Median arrival to resolution (min) | 95th percentile (min) |
| -------- | --------: | --------: | --------: |
| Incumbent rebase | 375 | 10.64 | 19.62 |
| Serial queue | 114 | 13.51 | 27.06 |
| Speculative queue | 120 | 4.00 | 4.01 |

Table: Resolution on one simulated workload with real local Git operations. Waiting for a first gate, human review and production performance require separate measurements.
