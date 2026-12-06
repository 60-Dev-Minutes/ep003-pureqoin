# 02 — Useful-work mining on real public data

```sh
make mining
```

1. A **worker** wallet registers with zero funds. The sponsor (validator v1)
   sends a 5,000-atom fee stipend (the worker needs 1,000 atoms to pay the claim fee).
2. The sponsor opens a `sum-v1` job over **120 monthly CO₂ means from NOAA's
   Mauna Loa Observatory (2015–2024)**, value = ppm × 100. Provenance and the
   source file's SHA-256 are in `code/pureqoin/fixtures/jobs/`.
   Reward 0.4 PQN escrowed from the sponsor + 0.1 PQN matched from the
   contribution pool (bootstrap only; capped).
3. The node **rejects** a claim from a different account (`not the designated
   worker`) and a wrong result (`incorrect result`).
4. `pqn-worker` computes `[count, sum, min, max]`, re-verifies it with an
   independent code path, signs and claims:

```json
{"result":"[\"120\",\"4952865\",\"39782\",\"42691\"]","exec_us":1,"verify_us":1,
 "payment_pqn":"0.50000000 PQN","finalized_height":13,"electricity_wh":"unmeasured"}
```

5. Worker balance: 5000 − 1000 fee + 50,000,000 = **50,004,000 atoms**.
6. A **duplicate** claim submitted to the node is rejected (`unknown or closed job`).

The task proves the *mechanism* (escrow, reserved worker, deterministic
verification, payout, rejection) — not that the computation has external value
or is "green".
