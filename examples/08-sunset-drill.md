# 08 — What happens when a signature family breaks

```sh
make sunset          # own 4-validator network
```

Real output (`evidence/2026-12-08/logs/sunset.log`):

```
rejected as expected (sunset-below-quorum): "certificate lacks quorum weight"      # 2 of 4 anchor keys
sunset suites: ['3']                                                              # ML-DSA-44 retired by 3 of 4
rejected as expected (erin-everyday-key-after-sunset)
rejected as expected (gina-frozen-no-recovery)
frank (hybrid) still spends: the SLH-DSA half carries the security
erin spends again                                                                 # recovered with her offline SLH-DSA key
erin  ['SLH-DSA-SHAKE-256s', 'ML-DSA-65'] live
gina  ['ML-DSA-44'] FROZEN
frank ['SLH-DSA-SHAKE-256s', 'ML-DSA-65'] live
block 19 QC signed with suites ['1', '2'] (1,2 = SLH-DSA)                         # after the vote suite was retired
rejected as expected (sunset-both-hash-suites)
```

1. A **sunset** needs SLH-DSA anchor signatures from validators with more than two-thirds of the
   voting weight. It permanently retires one signature suite.
2. Accounts whose only key family was retired can no longer spend. **With a recovery key** they move
   to new keys; **without one** they stay frozen (the chain cannot tell the owner from a thief).
   **Hybrid** accounts keep working because their hash-based half still holds.
3. If the **vote** suite is retired, validators sign votes with their hash-based anchor keys:
   consensus continues, more slowly.
4. Both hash-based suites can never be retired together.

Honest limits: payments an attacker made *before* the sunset stay final; between anchors, finality
rests on ML-DSA; who may trigger a sunset is a governance question needing independent review.
