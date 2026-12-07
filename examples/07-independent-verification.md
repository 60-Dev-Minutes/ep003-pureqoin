# 07 — Independent verification

```sh
make verify
```

Exports genesis + every finalized block, quorum certificate and anchor certificate, then replays
the chain twice: with the Rust client's own code and with the **independent Python verifier**
(stdlib + ctypes libcrypto; written from the documents only). They must agree on the final state
root, supply and anchored height.

Three public chain fixtures in `code/pureqoin/fixtures/` are replayed identically by the Rust,
Go and Python code paths:

| fixture | what it covers |
|---|---|
| `chain-sample-tvk2` | small live devnet export (registrations, payment, anchors) |
| `chain-sample-tvk2-full` | all 20 transaction kinds, jobs incl. inference pass/fail, channels with a reveal, evidence, stake transition, a sunset |
| `chain-sample-tvk2-sunset` | live network that retires suites 3, 5 and 2; later QCs signed with SLH-DSA |

The independent teams also found five spec problems while implementing (`DECISIONS.md` E-20…E-33).
