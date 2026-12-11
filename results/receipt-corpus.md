# Receipt corpus census

Fifty-four receipts across ten files, counted from the ledger files themselves:

| verdict | rows |
|---|---|
| ALLOW | 19 |
| REFUSE | 21 |
| ASK_OWNER | 12 |
| unverdicted (plan refused before any line was decided) | 2 |

Every receipt carries the core hash `1f8ea3342c085749e2d9e543531d56104f66083f1b65567a4f954708693858eb`,
the hash of the policy in force, the hash of the action as decided, the hash of the receipt
itself, and `executed: false`.

**Limit.** A verdict is not a verification. A receipt shows what was decided and under which
rule, not that the rule was wise.
