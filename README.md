# 60 Dev Minutes — Episode 3: PureQoin

**Can AI agents build a post-quantum cryptocurrency from a single specification
prompt — with real signatures, real distributed consensus, and a second
independent client that agrees with the first?**

PureQoin (PQN) is a research proposal for post-quantum money: hash-based
FIPS 205 SLH-DSA signatures, dual SHA-512 ‖ SHA3-512 commitments, Tendermint
BFT finality, zero-supply issuance, useful-work rewards and payment channels.
Its normative protocol TVK/1 and a "zero-to-hero" master prompt are in
[`source-docs/`](source-docs/). This episode takes that prompt and builds it.

> **Test networks only.** Not audited. No real funds, no mainnet, no token sale.

## What got built

| | Repository | What |
|---|---|---|
| Primary client | [PureQoin/pureqoin](https://github.com/PureQoin/pureqoin) (`code/pureqoin`) | Rust node + validator, CLI wallet, worker, explorer, benchmarks, independent Python verifier, fixtures, evidence |
| Second client | [PureQoin/pureqoin-go](https://github.com/PureQoin/pureqoin-go) (`code/pureqoin-go`) | Go full client written independently from the documents only |

## Results at a glance

* Zero-supply chain: **0 → 2 PQN (block 1) → 8 PQN (block 4)** from finalized
  state, 4 separate validator processes, each block certified by dual
  post-quantum signatures.
* **108/108 NIST ACVP** known-answer tests pass in two different SLH-DSA
  libraries (OpenSSL and Cloudflare CIRCL).
* **Gold gate**: 2 Rust + 2 Go validators run one chain; every quorum
  certificate carries signatures from both clients; three independent verifiers
  agree on the final state.
* Useful work on real NOAA CO₂ data; key rotation; encrypted backup; offline
  signing; 8 concurrent payment channels with a stale-close dispute.
* 10/10 fault scenarios (crashes, 2/2 partition, forged QCs, malformed frames,
  equivocation) and 8,000 adversarial consensus model runs with zero safety
  violations.
* Honest miss: L1 does **not** reach the aspirational 100 TPS (≈ 45 TPS
  finalized at 50 TPS offered on one laptop) — slow SHAKE-256s signatures in two
  sequential voting steps plus 2 s pacing; full benchmark matrix in
  `code/pureqoin/benchmarks/results/`.

Full scorecard and evidence: [`code/pureqoin/RESULTS.md`](https://github.com/PureQoin/pureqoin/blob/main/RESULTS.md).

## Functional examples

| # | Example | Command |
|---|---|---|
| 00 | [Setup and a fresh network](examples/00-setup.md) | `make bootstrap devnet` |
| 01 | [Zero-supply issuance + first payment](examples/01-zero-supply-issuance.md) | `make demo` |
| 02 | [Useful-work mining on public data](examples/02-useful-work.md) | `make mining` |
| 03 | [Key rotation and offline custody](examples/03-key-rotation-offline-custody.md) | `make upgrade` |
| 04 | [Payment channels and disputes](examples/04-payment-channels.md) | `make scale` |
| 05 | [Fault tolerance](examples/05-fault-tolerance.md) | `make faults` |
| 06 | [Two independent clients, one chain](examples/06-two-clients-one-chain.md) | `make interop` |
| 07 | [Independent verification](examples/07-independent-verification.md) | `make verify` |

## How it was made

See [`tracking/60-dev-minutes.md`](tracking/60-dev-minutes.md): timeline, human
interventions, agents used, tests, lines of code, and what went wrong.

```sh
git clone --recurse-submodules https://github.com/60-Dev-Minutes/ep003-pureqoin.git
```
