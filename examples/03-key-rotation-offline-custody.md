# 03 — Keys evolve, ownership stays: rotation, recovery, offline custody

```sh
make upgrade
```

* **Rotate** an everyday ML-DSA-44 account to a **hybrid** policy (SLH-DSA-SHAKE-256s AND
  ML-DSA-65: both signatures required). The old key is refused afterwards.
* **Lose the everyday key** and recover: the offline SLH-DSA recovery key (committed at
  registration) authorizes new keys. The lost key is refused afterwards.
* **Rotate the recovery key itself**: only possible with the current recovery key.
* Encrypted backup (Argon2id + AES-256-GCM) and restore; wrong secret refused.
* **Offline signing**: an online machine builds an unsigned payment; the offline wallet checks
  chain, recipient, amount, fee, expiry and policy on its own display and signs; a wrong chain
  ID is refused. Offline signing is not offline settlement.
* Both halves of a state root (SHA-512 and SHA3-512) are recomputed independently.

The account ID and address never change through any of this.
