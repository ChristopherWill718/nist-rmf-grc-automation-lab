# NIST RMF & GRC Automation Lab

A hands-on portfolio for a fictional federal contractor. Work through the NIST Risk Management Framework (RMF), then demonstrate how to turn a manual account review into repeatable evidence and a tracked remediation action.

**Start here:** [Lab setup](docs/lab-setup.md) → [AC-2 exercise](controls/AC-2/exercise.md) → [90-day roadmap](docs/roadmap.md).

## What the first demo shows

1. Review a fictional account inventory against two lab checks: documented approval and sign-in inactivity.
2. Run the same checks from Python or PowerShell. Both entry points use the same Python rules and write review evidence as CSV.
3. Verify exceptions, document a finding, and track it in a Plan of Action and Milestones (POA&M).
4. Change the fictional data, rerun the checks, and document what the new evidence shows.

The default run reviews eight synthetic accounts. The exercise gives the expected results and explains how to record your own run. The control matrix starts with all 20 entries marked **Not assessed** at the control level. This starter covers selected AC-2 checks and makes no claim of full control satisfaction, federal compliance, or an Authority to Operate (ATO).

## Quick start

From the extracted repository folder, on macOS or Linux with Python 3.10 or later:

```bash
python3 automation/account_audit.py
```

On Windows, use `py -3 automation/account_audit.py` or `python automation/account_audit.py`. The [lab setup](docs/lab-setup.md) includes the PowerShell command and GitHub publishing steps. Look for the generated CSV in `outputs/`.

## Repository map

| Path | Contents |
|---|---|
| [docs/](docs/) | Scenario, system boundary, lab setup, and 90-day learning roadmap |
| [controls/control-matrix.csv](controls/control-matrix.csv) | Twenty selected controls with owners, planned checks, methods, status and evidence |
| [controls/AC-2/](controls/AC-2/) | Beginner walkthrough and assessment record template |
| [automation/](automation/) | Python review engine and PowerShell entry point |
| [data/](data/) | Fictional account inventory and example POA&M entry |
| [templates/](templates/) | System Security Plan (SSP) and blank POA&M tracker |
| [evidence/](evidence/) | Instructions for labeling and reviewing evidence before publication |
| `outputs/` | Generated at runtime and ignored by Git |

## Evidence labels

| Label | Use |
|---|---|
| Expected synthetic result | Predicted walkthrough outcome or illustrative finding |
| Synthetic lab run | Report produced by executing the script against fictional data |
| Lab system observation | Manually executed check on a local training system, if you add one later |
| Not assessed | Control-level assessment remains pending |

A synthetic lab run tests the automation against its fixture. Use an assessment record to document what you executed, observed and reviewed. Keep employer and military data, credentials, real user details, and operational screenshots out of the lab and its Git history.

## References

- [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [NIST SP 800-53A Rev. 5 — Assessment Procedures](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final)
- [NIST announcement for Release 5.2.0](https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls)
- [NIST SP 800-53B — Control Baselines](https://csrc.nist.gov/pubs/sp/800/53/b/upd1/final)
- [NIST SP 800-37 Rev. 2 — Risk Management Framework](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
- [NIST SP 800-18 Rev. 2 — System Plans](https://csrc.nist.gov/pubs/sp/800/18/r2/final)
- [FIPS 199 — Security Categorization](https://csrc.nist.gov/pubs/fips/199/final)
