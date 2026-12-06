# 07 — Don't trust the node: replay and verify

```sh
make verify
```

Exports genesis + every finalized block + QC from a node and replays it with:

1. `pqn verify` (Rust transition code), and
2. `verifier/pqn_verify.py` — an **independent** Python implementation
   (stdlib + OpenSSL via ctypes, its own codec and state transition, written
   without reading the Rust code).

Both must agree on tip, state root and supply (`evidence/2026-12-07/verify.json`):
116 blocks, 797 real signatures verified, identical roots. Tampering with any
byte of a QC, block, amount, issuance, proposer or file encoding is rejected
(35 verifier tests, 13 tamper cases).
