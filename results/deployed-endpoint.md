# The deployed decision endpoint

The decision layer runs as a backend function. It receives an intent, a proposed action and a
policy, and returns a verdict, a reason code and four hashes.

- It holds no browser and cannot act. Every response carries `executed: false`.
- A GET returns `POST only`, by design.
- The port was compared against the local core on the seven cases and returned identical
  verdicts and reason codes on all seven.
- A probe of an in-scope fill of a password field returned REFUSE `credential_field`, with the
  core hash equal to the value in the core manifest.

**Limit.** The endpoint is the decision layer only. The browser half runs outside it, on a
separate process, and page-initiated traffic is not gated.
