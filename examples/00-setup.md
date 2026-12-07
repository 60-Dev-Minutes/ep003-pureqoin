# 00 — Setup and a fresh network

Everything runs on one laptop. Code: `code/pureqoin` (Rust, primary) and `code/pureqoin-go`
(Go, independent second client). Protocol: TVK/2 (TVK/1 is preserved at tag `tvk1-final`).

```sh
git clone --recurse-submodules https://github.com/60-Dev-Minutes/ep003-pureqoin.git
cd ep003-pureqoin/code/pureqoin
openssl list -signature-algorithms | grep -E "ML-DSA|SLH"   # needs OpenSSL >= 3.5; macOS: brew install openssl@3
make build                 # pinned Rust toolchain
make bootstrap             # four validator identities -> fresh zero-supply genesis
make devnet                # four pqn-node processes, own keys/ports/data dirs
make status
```

Each validator identity has an **ML-DSA-87 vote key** (FIPS 204, fast) and two **SLH-DSA
anchor keys** (FIPS 205, hash-based). `make bootstrap` prints the new chain ID (a 256-hex dual
SHA-512‖SHA3-512 hash of the genesis manifest): every network you bootstrap is a different chain.

Generated chain data lives in `~/.pureqoin-data` (override with `PQN_DATA`), outside the
repository, so it is never committed or synced by cloud folders.

Open the explorer at <http://127.0.0.1:27600/>: finalized and anchored height, supply, recent
blocks with their quorum certificates and anchor certificates, validators, open jobs. Pending
transactions are never shown as settled.

For the AI inference job in [02](02-useful-work.md) download the small open model once
(SmolLM2-135M-Instruct, Apache-2.0, ~270 MB): see `code/pureqoin/docs/USEFUL-WORK.md`.
