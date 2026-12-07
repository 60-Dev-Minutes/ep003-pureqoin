# 04 — Payment channels and routed payments

```sh
make scale
```

1. **8 bilateral channels**, 200 off-chain updates each, ML-DSA-44 signatures: ≈ 9,000 conditional
   updates/s, acknowledgement p50 0.8 ms. One channel is closed with a **stale** state; the other
   party challenges with the newest state; an early settle and a stale re-challenge are refused;
   after the time-based dispute window everything settles and totals match exactly.
2. **Multi-hop through a hub**: A → hub → B with **hash locks** (B's secret preimage releases both
   locks). 499 payments routed off-chain (≈ 370/s on one thread, four joint states each). The last
   payment is left unresolved: B reveals the preimage **on chain**, the hub learns it there and
   claims upstream, and both channels settle with correct totals.

Channel receipts are **conditional** until settlement; L2 numbers are never counted as L1 TPS.
Hash locks are post-quantum (they only need a hash function).
