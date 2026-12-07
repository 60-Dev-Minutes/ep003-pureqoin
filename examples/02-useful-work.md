# 02 — Useful work: data, hard search and AI inference

```sh
make mining
```

No hashing race: a sponsor escrows a reward for one reserved worker, the work is checked, the
reward is released once. Three kinds of work (real output, `evidence/2026-12-08/logs/mining.log`):

**1. Data aggregation (`sum-v1`)** — 120 monthly NOAA Mauna Loa CO₂ means. The chain recomputes
the result.

```
rejected as expected (substituted-worker): "invalid: not the designated worker"
rejected as expected (wrong-result): "invalid: incorrect result"
rejected as expected (duplicate-claim): "invalid: unknown or closed job"
```

**2. Hard to find, cheap to check (`sat-v1`)** — a 4-SAT formula with 1,500 variables and 12,000
clauses. The worker's WalkSAT search took 830 ms here (harder instances take minutes); the chain
checks the assignment in one pass over the clauses.

```
rejected as expected (wrong-assignment): "invalid: assignment does not satisfy the formula"
```

**3. AI inference (`infer-v1`)** — a real open-weight model (SmolLM2-135M-Instruct) answers a
prompt. The worker posts a collateral; a designated verifier re-scores the claimed output in one
teacher-forced pass (≈ 0.27 s here vs ≈ 1.8 s for the worker's generation).

```
honest worker: 99998000 -> 149996000 atoms   (+0.5 PQN reward, collateral back, 2 fees)
cheating worker: 20000000 -> 9998000 atoms   (0.1 PQN collateral lost, no reward, 2 fees)
```

The honest output re-scores with a logit gap of exactly 0 (the runtime is deterministic); the
tampered token is caught. A third job with `check_ppm 0` is paid without a check: sampling
(e.g. 10 % of jobs) is what keeps verification overhead around 9 %.

Honest limits: inference checks are **probabilistic and economic**, not a proof that a model ran;
they trust the designated verifier; prompts are public. Energy is not metered.
