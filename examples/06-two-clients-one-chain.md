# 06 — Two independent clients, one chain (gold gate)

```sh
make interop         # needs Go 1.26 and ../pureqoin-go built
```

The Go client was written by a separate agent **from the documents only** (no Rust code read),
with a different post-quantum library (Cloudflare CIRCL instead of OpenSSL).

* Both CLIs produce **byte-identical** TVK/2 genesis files.
* 2 Rust + 2 Go validators: every quorum certificate needs both clients; blocks 1–8 are identical
  on all four nodes; 4 Go-led and 4 Rust-led rounds finalize.
* **Anchor certificates** (SLH-DSA) are signed by validators of both clients.
* A Rust-signed registration submitted to a Go node finalizes; a Go-signed payment submitted to
  a Rust node finalizes.
* Kill a Go validator → 2 Rust + 1 Go keep finalizing; kill a Rust validator → 1 Rust + 2 Go keep
  finalizing; restarted nodes resync.
* Exports from **each** client verify identically with the Rust, Go and Python verifiers.
