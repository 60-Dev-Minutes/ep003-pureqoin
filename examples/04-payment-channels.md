# 04 — Scaling with prefunded bilateral channels

```sh
make scale            # PAIRS=8 UPDATES=100 by default
```

Real result (`evidence/2026-12-07/scale.json`):

| | |
|---|---|
| channels opened (L1 finalized) | 8, each funded with 1,000,000 atoms |
| off-chain updates | 800, each = 2 SLH-DSA signatures + 2 verifications, exchanged over TCP between the two parties |
| aggregate conditional throughput | 124 updates/s; ack latency p50 61 ms, p95 83 ms |
| dispute | channel 0 closed by A with **stale** seq 1; B challenged with seq 100 |
| rejected by node | stale re-challenge (seq 1 < 100), settle before deadline |
| settlement | after the 100-block window; Σ settled balances = Σ deposits = 8,000,000 ✔ |

Channel payments are **conditional** — final only through the funded channel
plus dispute monitoring; they are reported separately from L1 TPS.
