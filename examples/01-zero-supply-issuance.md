# 01 — Zero supply, time-based issuance, final and anchored payments

```sh
make demo
```

Real output (`code/pureqoin/evidence/2026-12-08/logs/demo.log`):

```
height 1: +5547 ms of consensus time -> supply 5.54700000 PQN (two nodes agree)
height 2: +5033 ms of consensus time -> supply 10.58000000 PQN (two nodes agree)
height 3: +5021 ms of consensus time -> supply 15.60100000 PQN (two nodes agree)
block 1 QC: 3 ML-DSA-87 precommits, round 0
```

* Genesis has **no allocations**: supply is 0. Coins appear only in finalized blocks: each block
  mints **1 PQN per second of consensus time** since the previous block (max 60 s per block),
  80 % to the scheduled validator, 20 % to the contribution pool. An idle devnet makes a
  heartbeat block every 5 s, so supply grows about 5 PQN per block here.
* Supply values are read back from finalized history on two different nodes and checked
  against the block times (`GET /v1/state/{h}`), not from a UI.

Then a wallet with an **everyday ML-DSA-44 key** and an **offline SLH-DSA recovery key** registers
(only the hash of the recovery key goes on chain), and validator v0 pays it 1.5 PQN:

```sh
pqn keygen --out alice --suites 3 --recovery-out alice-recovery
pqn --wallet alice register --wait
pqn --wallet ~/.pureqoin-data/devnet/v0/key send --to <alice id> --amount 1.5PQN --wait
#  PENDING  <txid> (admitted to mempool — not final)
#  {"status":"FINALIZED","finality":"final","qc_signatures":3,...}
pqn wait-anchored <txid>
#  {"finality":"anchored","height":5,...}
```

Every receipt says how settled it is: **pending** (admitted), **final** (a quorum certificate of
ML-DSA-87 votes from ≥ 3 of 4 validators, within a block) and **anchored** (covered by an SLH-DSA
certificate that re-certifies the chain every anchor window; 30 s on the devnet, 5 min by default).
