# 05 — Faults: crashes, partitions, forgeries

```sh
make faults            # separate network on ports 28600+/29600+
```

| Scenario | Result |
|---|---|
| 1 of 4 validators down | 3/4 keep finalizing (2+ blocks / 15 s) |
| 2 of 4 down | **no finality** (0 blocks) — safety over liveness |
| restart both | they sync and finality resumes |
| 2/2 partition | no finality on either side; heal → resumes; one block id per height everywhere |
| SIGKILL mid-height + restart | vote state restored from disk; **0 equivocations** |
| late join (fresh data dir, non-validator) | replays from genesis; state root matches |
| forged commits to a fresh node | 2-of-4 QC, corrupted signature, duplicated signer, QC for another block, out-of-order block: all rejected; genuine commit accepted |
| malformed frames | garbage, non-canonical, oversize, zero-length, wrong chain, no hello: all disconnected; node healthy |
| malformed txs | overflow, unknown suite, duplicate signatures, short signature, unknown type: HTTP 400 |
| equivocation | validator signs two different prevotes → detected, evidence file written, evidence tx finalized |
