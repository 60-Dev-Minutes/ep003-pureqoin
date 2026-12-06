# 00 — Setup and a fresh network

Everything runs on one laptop. Code: `code/pureqoin` (Rust, primary) and
`code/pureqoin-go` (Go, independent second client).

```sh
git clone --recurse-submodules https://github.com/60-Dev-Minutes/ep003-pureqoin.git
cd ep003-pureqoin/code/pureqoin
openssl version            # needs OpenSSL >= 3.5 (SLH-DSA); macOS: brew install openssl@3
make build                 # pinned Rust 1.100.1 via rust-toolchain.toml
make bootstrap             # four INDEPENDENT validator keygens -> fresh zero-supply genesis
make devnet                # four pqn-node processes, own keys/ports/data dirs
make status
```

`make bootstrap` prints the new chain ID (a 256-hex dual SHA-512‖SHA3-512 hash of
the genesis manifest). Every network you bootstrap is a different chain:
the same protocol does not mean the same chain.

Open the explorer at <http://127.0.0.1:27600/>: finalized height, supply,
recent blocks with their quorum certificates (round · signers), validators,
open jobs. Pending transactions are never shown as settled.
