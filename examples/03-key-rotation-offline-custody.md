# 03 — Cryptographic evolution and offline custody

```sh
make upgrade
```

* **Rotation**: `carol` starts with one SLH-DSA-SHA2-256f key and adds a
  SLH-DSA-SHAKE-256s key. The old policy signs the `rotate` tx, the new policy
  signs a `consent` witness. Her account ID and balance don't change;
  `policy_version` goes 0 → 1.
* **Obsolete key rejected**: a payment signed only with the old single key is
  rejected by the node (`bad witness`); the dual-signed payment finalizes.
* **Encrypted backup**: Argon2id (64 MiB, t=3, p=1, random salt) + AES-256-GCM
  with a 256-bit recovery secret. Restore is byte-identical; a wrong secret fails.
* **Offline signing**: the online machine builds an *unsigned* payment
  (`pqn tx build-pay`); the offline wallet shows chain, sender/recipient
  addresses, amount, fee, nonce, expiry and policy, **refuses a wrong chain
  ID**, signs; the online machine submits; it finalizes. Offline signing is not
  offline settlement.
* **Dual commitments**: the script recomputes both halves of a live state root
  (SHA-512 and SHA3-512 of the canonical state bytes) in Python and checks
  they match the node.
