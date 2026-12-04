# CAIN-42 — trinity audits

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

The three-part audit pattern applied to four records: **FALSEWORK** (fabrication scan) → **KEYSTONE** (independent witness that must fail on a broken system) → **PROOFLOOP** (signed record + offline verifier).

| Record | FALSEWORK | Witness | Result |
|---|---|---|---|
| CAP-1 capacity | REAL | real 1.000/1.000, broken 0.000 | 128-slot ceiling; 64-slot admission |
| CAP-2 scaling | REAL | real 1.000/1.000, broken 0.000 | 160-slot admission; 256-slot growth; **PARTIAL** |
| ARC system | REAL | real 3/3, broken 0/3 | ARC-AGI-1 10/400 (E280) |
| Name claim | REAL | witness PASS; fabricated proof **FAIL** | name **NOT supported** |

Each folder carries its `FALSEWORK.json`, witness output, `LOOP.json` and the result file. `verify_trinity.py` re-checks the numbers and the witness outcomes.

**The limit:** these tools prove what a record says and that a system is not fabricated. They cannot make a claim true. The name claim fails its own declared criteria; the ARC score is 2.5%; external attestations are 0.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
