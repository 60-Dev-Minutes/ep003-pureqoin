# 05 — Fault tolerance

```sh
make faults          # separate network, ports 28600+/29600+
```

| Scenario | Expected | Result |
|---|---|---|
| 1 of 4 validators down | 3/4 keep finalizing | pass |
| 2 of 4 down | no quorum, no finality | pass |
| restart the two | they sync, finality resumes | pass |
| 2/2 partition | no finality on either side; heal → one block id everywhere | pass |
| SIGKILL mid-height | restart from persisted vote state, no conflicting vote | pass |
| late join, fresh data dir | full replay, same state root | pass |
| forged / below-quorum / duplicate-signer QC, tampered block, future block | refused | pass |
| malformed, oversize, zero-length, wrong-chain, pre-hello frames | disconnect | pass |
| overflow, unknown suite, short ML-DSA signature, TVK/1 version, two-lattice policy | HTTP 400 | pass |
| equivocation (two conflicting prevotes) | detected, evidence recorded on chain | pass |

The network halts rather than accept weaker confirmations; it never rewrites a final block.
