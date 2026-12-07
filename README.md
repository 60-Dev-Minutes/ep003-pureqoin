# 60 Dev Minutes — Episode 3: PureQoin

**Can AI agents build a post-quantum cryptocurrency from a single specification prompt — with
real signatures, real distributed consensus, and a second independent client that agrees with
the first? And when the measurements show the design falls short, can they fix the design?**

PureQoin (PQN) is a research proposal for post-quantum money built around three goals:

1. **Cryptocurrency evolves with cryptography** — if a signature scheme breaks, accounts survive.
2. **Mining is green and has a purpose** — no hashing race; rewards for useful work, including AI inference.
3. **Payments on par with instant banking** — final in about a second, at real volume.

The original protocol (TVK/1), whitepaper v0.6 and "zero-to-hero" master prompt are in
[`source-docs/`](source-docs/). This episode built that prompt, measured it, found that a
hash-only design cannot reach goal 3, redesigned it as **TVK/2**, and built and verified that too.

> **Test networks only.** Not audited. No real funds, no mainnet, no token sale.

## What got built

| | Repository | What |
|---|---|---|
| Primary client | [PureQoin/pureqoin](https://github.com/PureQoin/pureqoin) (`code/pureqoin`) | Rust node + validator, CLI wallet, worker with a pure-Rust AI inference runtime, explorer, benchmarks, independent Python verifier, fixtures, evidence |
| Second client | [PureQoin/pureqoin-go](https://github.com/PureQoin/pureqoin-go) (`code/pureqoin-go`) | Go full client written independently from the documents only |
| Website | [PureQoin/pureqoin-site](https://github.com/PureQoin/pureqoin-site) | pureqoin.com landing page |

## Results at a glance (TVK/2)

* **Two post-quantum signature families with separate jobs**: ML-DSA (FIPS 204) for everyday
  payments and votes, SLH-DSA (FIPS 205) for offline recovery keys and chain anchors. NIST ACVP
  known-answer tests pass in two different libraries (OpenSSL and Cloudflare CIRCL).
* **Sunset drill**: a broken suite is retired by a hash-signed validator quorum; accounts recover
  with their offline key, accounts without one freeze, hybrids keep working, and consensus continues
  on hash-based signatures when the vote suite itself is retired.
* **Useful work that includes real AI inference**: a small open-weight model answers prompts; a
  verifier spot-checks outputs in one pass; an honest worker is paid and a cheating worker loses
  its collateral. Plus data aggregation and hard search problems the chain checks instantly.
* **988 TPS finalized at 1,000 offered** (4 validators, one laptop, 60 s), **p95 finality 1.46 s**.
  TVK/1 managed about 10 TPS stable on a realistic link.
* **Gold gate again**: 2 Rust + 2 Go validators run one TVK/2 chain; every quorum certificate and
  anchor certificate carries signatures from both clients; three independent verifiers agree.
* 10/10 fault scenarios; the independent teams found five real spec problems, all fixed.
* Honest limits: one physical machine (no independent operators yet), WAN emulated, energy modeled
  not metered, inference verification is economic, not a proof.

Full scorecard and evidence: [`code/pureqoin/RESULTS.md`](https://github.com/PureQoin/pureqoin/blob/main/RESULTS.md)
(TVK/1 results: `docs/RESULTS-TVK1.md`).

## Functional examples

| # | Example | Command |
|---|---|---|
| 00 | [Setup and a fresh network](examples/00-setup.md) | `make bootstrap devnet` |
| 01 | [Zero supply, time-based issuance, final and anchored payments](examples/01-zero-supply-issuance.md) | `make demo` |
| 02 | [Useful work: data, hard search and AI inference](examples/02-useful-work.md) | `make mining` |
| 03 | [Keys evolve, ownership stays](examples/03-key-rotation-offline-custody.md) | `make upgrade` |
| 04 | [Payment channels and routed payments](examples/04-payment-channels.md) | `make scale` |
| 05 | [Fault tolerance](examples/05-fault-tolerance.md) | `make faults` |
| 06 | [Two independent clients, one chain](examples/06-two-clients-one-chain.md) | `make interop` |
| 07 | [Independent verification](examples/07-independent-verification.md) | `make verify` |
| 08 | [What happens when a signature family breaks](examples/08-sunset-drill.md) | `make sunset` |
| 09 | [Performance](examples/09-performance.md) | `make benchmark` |
| 10 | [From TVK/1 to TVK/2: measuring, then redesigning](examples/10-from-tvk1-to-tvk2.md) | — |

## How it was made

See [`tracking/60-dev-minutes.md`](tracking/60-dev-minutes.md): timeline, human interventions,
agents used, tests, lines of code, and what went wrong.

```sh
git clone --recurse-submodules https://github.com/60-Dev-Minutes/ep003-pureqoin.git
```
