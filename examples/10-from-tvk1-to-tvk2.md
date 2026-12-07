# 10 — From TVK/1 to TVK/2: measuring, then redesigning

Episode 3 built the protocol exactly as specified (TVK/1, hash-based signatures only), ran it,
and measured it. The measurements showed which goal the design could not reach, and why.
That led to TVK/2.

## What TVK/1 measured (same Apple M4 Max, 4 validators)

| | TVK/1 |
|---|---:|
| Smallest payment (one SLH-DSA-SHA2-256f signature, hex) | ~100 KB |
| Quorum certificate (3 validators × 2 SLH-DSA signatures) | ~479 KB |
| Block interval floor | ~3.1 s |
| Stable throughput at 20 ms RTT | ~10 TPS |
| Storage per node while idle | ~23 GB/day |

One full benchmark run filled 77 GB of disk in an hour, and the run was stopped.

## The diagnosis

All signatures were SLH-DSA (FIPS 205): conservative, but 30–50 KB per signature and up to half a
second to sign. Every vote, every payment and every certificate paid that price.

## The redesign (TVK/2)

Use **two families for two jobs**:

* **ML-DSA** (FIPS 204, lattice): everyday payments (2.4 KB) and validator votes (sub-millisecond).
* **SLH-DSA** (FIPS 205, hash-based): offline recovery keys and an *anchor* certificate every few
  minutes that re-certifies the chain.

If either family breaks, validators retire it with a hash-signed **sunset** and owners move to new
keys with their recovery key ([08](08-sunset-drill.md)). Other changes: issuance by consensus
time (1 PQN/s) instead of per block, blocks as soon as payments wait, compressed storage with
snapshots, inference jobs with spot checks, hash-locked multi-hop channels.

Spec: `code/pureqoin/docs/PROTOCOL-TVK2.md` · design note: `code/pureqoin/docs/proposals/TVK2-DESIGN.md`
· whitepaper v0.7: `code/pureqoin/docs/WHITEPAPER.md` (the original v0.6 is in `source-docs/`).

## Same rigor the second time

TVK/2 was again implemented three times, independently: the Rust reference client, the Go client
(written from the documents only) and the Python verifier (documents only). The independent teams
found five real design problems while implementing — including a race between settling a channel
and revealing a payment secret, and a sunset that would have frozen the validator set forever —
and each was fixed in the spec (`DECISIONS.md` E-20 … E-33).

## Result

| | TVK/1 | TVK/2 (4 validators, localhost, 60 s) |
|---|---:|---:|
| Finalized throughput | ~50 TPS (p95 6.5 s) | **988 TPS** at 1,000 offered (p95 1.46 s) |
| Payment size | ~100 KB | ~5.5 KB hex on the wire, ~3.5 KB stored |
| Quorum certificate | ~479 KB | ~14 KB |
| Idle storage | ~23 GB/day/node | ~0.1 GB/day/node |
| Post-quantum | yes (one family) | yes (two families, sunset + recovery) |

Both versions remain: TVK/1 at git tag `tvk1-final` in `code/pureqoin`, TVK/2 on `main`.
