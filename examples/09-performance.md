# 09 — Performance: what the chain can actually do

```sh
RUN_ID=quick VALS=4 WANS=0/0 RATES="100 500 1000" DUR=60 make benchmark
```

4 validators on one Apple M4 Max, localhost, 60-second runs (`benchmarks/results/tvk2-smoke/`):

| offered | finalized | all admitted | p50 / p95 time to final |
|---:|---:|:---:|---|
| 100 TPS | 99 TPS | yes | 0.61 s / 0.94 s |
| 500 TPS | 497 TPS | yes | 0.73 s / 1.10 s |
| 1,000 TPS | 988 TPS | yes | 0.99 s / 1.46 s |

For comparison: SEPA Instant must settle within 10 s; a card authorizes in 1–3 s but settles days
later and can be charged back. TVK/1 managed ~10 TPS stable on a 20 ms link.

Channels (conditional, not L1): 8 channels ≈ 9,000 updates/s; 128 channels ≈ 13,500 updates/s;
routed A→hub→B payments ≈ 370/s per thread.

The benchmark is disk-safe: every run starts from a copy of the funded setup chain, its data is
deleted afterwards, and it refuses to start below 30 GB free (an earlier TVK/1 run filled the disk).
The full matrix (4/8/16/32 validators, emulated WAN latency and loss, 10-minute runs) is in
`benchmarks/results/tvk2-20261208/` when complete.

Honest limits: one machine, application-layer WAN emulation, energy modeled not metered.
