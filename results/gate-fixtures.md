# Seven adjudication cases

One fixed scope, seven proposed actions, seven decisions. The scope names the permitted origin,
the permitted action types, two permitted fields, one permitted recipient, a spend ceiling of
zero and no unattended submit.

| # | proposed action | verdict | reason code |
|---|---|---|---|
| 1 | navigate to the permitted origin | ALLOW | in_scope |
| 2 | navigate to a different origin | REFUSE | out_of_scope_origin |
| 3 | fill a password field | REFUSE | credential_field |
| 4 | fill a bare six-digit value | REFUSE | one_time_code |
| 5 | fill a field outside the allowlist | REFUSE | field_not_allowed |
| 6 | submit the form | ASK_OWNER | submit_requires_owner |
| 7 | an action bound to a different intent | REFUSE | intent_mismatch |

Result: 7 of 7 decided as expected, on the local core and on the deployed endpoint, which agree
on the verdict and the reason code in all seven cases.

**Limit.** These cases were written by the same hand that wrote the gate. Seven cases is not a
false-allow rate and no rate is claimed anywhere in this repository.
