# 60 Dev Minutes — tracking (Episode 3)

## Timeline (2026-12-07, NZDT; from git and evidence timestamps)

| Time | Milestone |
|---|---|
| 10:12 | Prompt: "navigate the docs, analyse, use MASTER-PROMPT.md, ask questions first" |
| 10:12–10:20 | Docs analysed; protocol digest verified (`e576ee91…4034`); spec ambiguities listed; 2 rounds of questions |
| 10:27 | Core: canonical codec, OpenSSL SLH-DSA adapter, **108 NIST ACVP KATs pass**, ledger, consensus engine |
| 10:45 | Consensus model testing (Byzantine/crash/partition); found & fixed a laggard-stall → commit path |
| 10:49 | Errata E-01…E-14, interop conventions, signed 117-block conformance fixture; **two independent agents launched** (Python verifier, Go client) |
| 10:59 | Rust node + wallet; **4-process devnet finalizing; supply 2 → 8 PQN** |
| 11:01 | Independent Python verifier agrees on all 117 fixture blocks |
| 11:04 | demo / mining (NOAA CO₂) / upgrade (rotation, backup, offline signing) |
| 11:13 | Fault suite: 10/10 scenarios |
| 11:14 | 8-channel scale test with dispute + settlement |
| ~11:40 | Go client done: 117/117 fixture roots, 108/108 KATs with CIRCL |
| **11:51** | **Gold gate: 2 Rust + 2 Go validators on one chain** (≈ 1 h 39 min after the prompt) |
| 11:57 | Full §11 benchmark matrix launched (≈ 24 h machine time, unattended) |
| ~12:15 | Docs, scorecard, evidence manifest, this episode repo |

## Part 2 — TVK/2 (2026-12-08, NZDT; from file timestamps)

| Time | Milestone |
|---|---|
| 2026-12-07 | Full TVK/1 benchmark stopped: 77 GB of node data in an hour nearly filled the disk |
| 08:54 | Owner asks how to reach all three goals; design proposal written (`docs/proposals/TVK2-DESIGN.md`) |
| after 08:54 | Owner approves: "if this goals are met, and this is still a decentralized Post quantum safe method then please update the whole shebang" |
| 09:05 | TVK/2 spec draft (`docs/PROTOCOL-TVK2.md`) |
| 09:18 | Open-weight model downloaded (SmolLM2-135M-Instruct, Apache-2.0) |
| 09:32 | First TVK/2 devnet + demo; first fixture; **two independent agents launched** (Python verifier, Go client) |
| 09:44 | NIST ACVP ML-DSA known-answer tests pass |
| 09:47 | Sunset drill passes (incl. consensus on SLH-DSA after the vote suite is retired) |
| 09:56 | Full fixture covering all 20 transaction kinds |
| 09:59 | Fault suite 10/10 |
| **10:15** | **TVK/2 gold gate: 2 Rust + 2 Go validators on one chain** |
| 10:22 | 1,000 TPS smoke run: 988 TPS finalized, p95 1.46 s |

What went wrong in part 2 (and was fixed):

* Sunset certificates did not fit the transaction size limit → spec erratum E-21.
* The independent Python team found four design problems (settle racing a reveal, a sponsor
  judging its own job, a sunset freezing the validator set, unchecked consent bytes) → E-28…E-33.
* A performance bug re-hashed the whole state on every incoming transaction (~8 tx/s admission)
  until fixed.
* The machine's `~/Documents` is synced by iCloud Drive, which duplicated benchmark folders
  ("v0 2") and broke a run → chain data moved to `~/.pureqoin-data`, outside the repository.

## Human interventions

Part 2: one approval of the TVK/2 direction; earlier questions about storage, cost and the goals.

1. Answered 2 question rounds: separate `PureQoin` GitHub org; aim for gold
   (second client); full benchmark cross-product; record errata and keep going;
   push to main at milestones.
2. Created the `PureQoin` GitHub organization (the CLI cannot).
Nothing else — no code review, no debugging, no test fixes by a human.

## Agents

| Agent | Task | Size |
|---|---|---|
| Main session (Claude Opus 5.5) | spec analysis, Rust core/node/wallet/worker/bench, scripts, tests, docs, integration | — (see billing `/cost`) |
| Independent verifier agent | Python verifier from documents only | ≈ 165k tokens, 12 min |
| Independent client agent | Go full client from documents only | ≈ 338k tokens, 39 min |
| Independent verifier agent (TVK/2) | Python verifier ported to TVK/2 from documents only | ≈ 285k tokens |
| Independent client agent (TVK/2) | Go client ported to TVK/2 from documents only | ≈ 395k tokens |

## Tests and size

| | |
|---|---|
| Rust tests | 26 test functions (unit, ACVP KAT, ledger, consensus model, fuzz) |
| Python verifier | 35 tests (13 tamper cases) |
| Go client | 23 test functions incl. fuzz |
| Operational | 10 fault scenarios, 12 interop checks |
| LOC (non-blank) | Rust 6,636 (+1,439 tests); Python 1,612; shell 626; Go 5,400 (+1,663 tests) |

## What went wrong (and was fixed)

* Model testing: a Byzantine validator sending different precommits to
  different peers could strand an honest node → added the commit-message path.
* Go team: lost messages could stall honest nodes → Rust node re-gossips held
  votes after 3 s without progress.
* Performance: repeated hashing of 20 MB blocks cost ~1.5 s per block → removed
  redundant hashing (no verification skipped).
* Scripts: a bash `local` expansion bug and a stale process made one interop run
  look like a fork — investigated, root-caused, no protocol fault.
* A near miss: generated devnet directories with secret keys were not yet
  git-ignored when a commit was started; the commit was stopped before
  anything was pushed; history audited clean; `.gitignore` hardened.
