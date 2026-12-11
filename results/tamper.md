# Tamper test on the receipt chain

Each receipt carries the hash of the previous row. Three checks:

| check | expected | observed |
|---|---|---|
| an untouched chain | intact | intact |
| a rewritten action | detected | detected |
| a deleted middle row | detected | detected |

Result: 3 of 3.

**Limit.** This proves the chain can fail when the bytes change. It does not prove that every
row was written honestly in the first place.
