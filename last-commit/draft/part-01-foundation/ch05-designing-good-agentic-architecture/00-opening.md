An agent workflow can pass every component check and still fail as an engineering system. The model answers cleanly, the tool writes the file, and the test runner exits green, yet nobody established whether the commit under test is the commit about to merge or whether the worker could edit its own test file first. An architecture diagram tracing every API call down to the last arrow can look spotless while leaving both questions wide open.

Inspect the last agent change your team accepted. Does its receipt bind the exact revision checked, the worker's scoped grant, and the person who authorized the release? When a worker passes checks on its branch and submits a different revision for merge, upgrading to a stronger model leaves the exact same structural hole behind.

In semiconductor control I learned to ask which interlock would still work if the operator ignored the reminder. Try that question on the grant attached to your last release. <!-- illustrative -->
