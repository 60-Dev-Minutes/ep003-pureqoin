# 06 — Gold gate: two independent clients, one chain

```sh
cd code/pureqoin-go && make build && cd ../pureqoin
make interop
```

The Go client was written by a separate agent **only from the specification
documents** (no Rust code), with a different SLH-DSA library (Cloudflare CIRCL
instead of OpenSSL) and a different database (bbolt instead of SQLite).

* Two Rust (`pqn keygen`) and two Go (`pqn-go keygen`) validator identities
  form one genesis — **both CLIs produce byte-identical genesis files**.
* With 2 + 2 validators every quorum (3 of 4) needs **both** clients.

```
height 1..8: same block id on all 4 nodes; every QC has Rust AND Go signatures
go-led blocks finalized: 4   rust-led: 4
```

* A payment signed by the Rust wallet and submitted to the **Go** node
  finalizes, and vice versa.
* Kill a Go validator → 2 Rust + 1 Go keep finalizing; restart → it resyncs from Rust peers.
* Kill a Rust validator → 1 Rust + 2 Go keep finalizing.
* Exports from **each** client are verified by **three** verifiers (Rust,
  Go, independent Python) with the same final state root.
