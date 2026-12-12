# When the sender disappears

After the preface exercise, run `python -m pytest -q companion/recovery` from the archive root with pytest installed. Predict the result of the restart test before you read it. The warning reaches the mailbox. The sender disappears before it can record success. An operator revokes the grant and changes the request. What should the console say?

The mailbox keeps a unique receipt per ticket. A restarted sender looks there first, so it reports delivery even after a cancellation. An exception at the kill point simulates the lost acknowledgement. The test opens a fresh console against both existing databases. Try moving the exception just before the insert. Now the receipt is absent and the intervening correction wins.

A SQLite write lock orders corrections, permission changes and dispatch at one station. A correction committed first supersedes pending work. Once dispatch holds that lock, a correction has to wait. Expiry is checked at admission using a supplied clock. The only permitted effect is inserting a ticket into a simulated mailbox. The station has one operator, one standing permission and one current request. A new grant can authorize a still-pending request.

This exercise assumes a locally readable, durable mailbox with unique keys. A remote timeout leaves delivery unknown until the recipient can reconcile the ticket. Holding a local lock across a network call cannot provide this guarantee. Production work still needs authenticated operators, durable scheduling, bounded retries and evidence from real recipients.
