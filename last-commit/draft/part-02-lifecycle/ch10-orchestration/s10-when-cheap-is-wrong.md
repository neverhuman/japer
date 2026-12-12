## When Cheap Is Wrong {#sec-10-10}

Starting cheap saves quota on isolated leaves, yet cheap defaults backfire whenever a silent miss costs more than the tokens saved.

### Plans, Integration, and Security-Sensitive Change {#sec-10-10-1}

Three work classes break the start-cheap habit: architectural plans fanning out across leaves, integration seams, and security code touching credentials or parsers. A cheap mistake in a plan multiplies downstream. In our 12-order E-2 pilot, frontier planning with mid-tier workers cleared 10 of 12 orders (83.3%, 95% Wilson interval 55.2% to 95.3%) (Appendix C). <!-- E-2 --> Small planning with small workers fell to 2 of 12 strict passes (16.7%) and dropped schema keys on 10 of 12 runs before normalization (Appendix C). <!-- E-2 --> Route high-leverage work upward based on order receipts while human review guards security boundaries. <!-- E-2 --> <!-- index: E-2; planning; security-sensitive change -->

### The Cost of a Silent Failure {#sec-10-10-2}

Loud failures on cheap tiers cost pennies because failing tests trigger clean escalation, whereas silent failures invert the economics completely. A race condition or missed edge case slipping past thin tests wakes on-call staff and forces rollbacks that erase a month of token savings. I route upward whenever test coverage stays shallow.

### Single-Provider Projects and Guards {#sec-10-10-3}

Contract rules, data residency, or quality floors sometimes lock one repository to a single provider. On October 21, 2026, an owner order in Admiralty designated one project single-provider and specified a guard script to terminate and log banned agents across three hosts [@admiralty-playbook]. <!-- R-AD-21 S-21 --> Because neither the script nor a termination log sits in the pinned repository, that record documents standing policy rather than an observed kill event [@admiralty-playbook]. <!-- R-AD-21 S-21 --> Enforce provider limits in runtime controls and verify the guard fires. <!-- index: S-21; single-provider guard -->
