# AC-2 practical exercise — Account Management

**Time:** 35–50 minutes  
**Goal:** Trace an account exception from a manual inventory review through automation, triage, and a documented retest.

## A. Set the scope

Read the [scenario](../../docs/scenario.md) and the [AC-2 matrix row](../control-matrix.csv). Open the [synthetic inventory](../../data/accounts.synthetic.csv). Treat **2026-03-01** as the snapshot date. An enabled human account reaches the inactivity trigger at **30 elapsed calendar days**, including the 30th day. An enabled account without recorded approval is flagged first. An approved enabled service account and an enabled approved human account with a missing sign-in each require manual review. A disabled account is skipped.

Use these practice assessment methods adapted from the AC-2 assessment procedure. **Examine** the fictional policy and CSV. **Test** the script and compare its output to your predictions. For optional **interview** practice, ask a peer playing the identity lead how approvals are recorded, how service accounts are reviewed and how closures are verified. Label that conversation as role-play.

## B. Predict, then run

Before using the script, manually determine the status and rationale for each record. Estimate how long the manual pass took if you want to compare it with the automated run. Record the account count and time for each method alongside the timing conditions.

Run the default review as shown in [Lab setup](../../docs/lab-setup.md). Compare your observed results to this answer key.

| Account | Expected status | Why |
|---|---|---|
| user-001 | CLEAR | Approved and active within 30 days |
| user-002 | FLAG | Last sign-in was 45 days before the snapshot |
| user-003 | REVIEW | Human sign-in is missing |
| user-004 | SKIP | Account is already disabled |
| user-005 | FLAG | Enabled without recorded approval |
| user-006 | FLAG | Exactly 30 days since sign-in |
| user-007 | CLEAR | 29 days since sign-in |
| svc-001 | REVIEW | Approved service account requires manual review |

A FLAG is a sample rule exception. A REVIEW requires more evidence before disposition. A CLEAR addresses the sample checks for that row. A SKIP records exclusion from those checks.

## C. Create a POA&M item

Copy the blank [POA&M tracker](../../templates/poam-template.csv) to your working output directory. Use [the fictional example](../../data/poam.synthetic-example.csv) as a model. Document the missing approval for `user-005` as finding `F-AC2-001`. Include the report path, account ID, impact, owner, proposed milestone and a target date. For the two REVIEW rows, identify the additional records you would request.

## D. Simulate remediation and retest

1. Copy `data/accounts.synthetic.csv` to `outputs/accounts.retest.synthetic.csv` (the first run creates the directory).
2. Simulate disabling `user-005` by changing its `enabled` field to `false` in the copy. Keep its approval field unchanged.
3. Rerun the same rules against the copy. Use `python` or `py -3` in place of `python3` on Windows as needed.

```bash
python3 automation/account_audit.py --input outputs/accounts.retest.synthetic.csv --output outputs/ac2-retest.csv
```

4. Expect `user-005` to move from FLAG to SKIP and the count of flags to fall from three to two. Record what you actually observe using the [assessment record](assessment-record-template.md). For closure practice, verify that the change meets the scenario's remediation decision and record the retest evidence, reviewer, and date. Leave the other exceptions open for triage.

The script result covers the fictional missing-approval condition under these rules. An operational assessment would require evidence of approved policy, account lifecycle steps, ownership, and corroboration from authoritative records before determining control effectiveness.
