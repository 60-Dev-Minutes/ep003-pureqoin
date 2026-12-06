# 01 — Zero-supply issuance: 0 → 2 → 8 PQN

```sh
make demo
```

What happens (real output from `evidence/2026-12-07/demo.json`):

```
finalized state at height 0: supply 0 atoms
finalized state at height 1: supply 200000000 atoms      # 2 PQN
finalized state at height 4: supply 800000000 atoms      # 8 PQN
block 1 QC: 3 signers round 0                            # 3 of 4 validators, 6 SLH-DSA signatures
```

* There are **no allocations** in genesis. Coins only appear when a block is
  finalized by a quorum certificate (QC) of ≥ 3 of the 4 validators, each
  signing with **two** post-quantum signatures (SLH-DSA-SHA2-256f + SHAKE-256s).
* Reward per block R = 2 PQN: 80 % to the scheduled validator, 20 % to the
  contribution pool. Halving every 31,536,000 blocks, tail 0.1 PQN.
* The supply values are read back from *historical* finalized state on three
  different nodes (`GET /v1/state/{h}`), not from a UI.

Then a fresh wallet registers (free) and validator v0 pays it 1.5 PQN:

```sh
pqn keygen --out devnet/wallets/alice --suites 1
pqn --wallet devnet/wallets/alice register --wait
pqn --wallet devnet/v0/key send --to <alice id> --amount 1.5PQN --wait
#  PENDING  <txid> (admitted to mempool — not final)
#  {"status":"FINALIZED","height":6,"qc_signatures":3,...}
curl -s localhost:27602/v1/account/<alice id>     # liquid 150000000 — read from ANOTHER node
```

`PENDING` (HTTP 202) and `FINALIZED` (in a block with a verified QC) are always
reported separately.
