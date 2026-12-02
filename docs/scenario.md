# Simulated federal contractor scenario

**Organization:** Juniper Way Federal Services (fictional)  
**System:** Work Order Reporting System (WORS-LAB)  
**Mission:** Track fictional facilities maintenance work orders and produce weekly status reports for a simulated customer.

The operations team has been reviewing account exports in a spreadsheet. A supervisor asks you, acting as the GRC analyst, to make that review repeatable and produce a short evidence package for the system owner. The scenario provides fictional account approvals and sign-in dates. No customer system, federal connection, or real work-order dataset is used.

## System boundary

| Component or dependency | Scope | Function |
|---|---|---|
| Local lab workstation and extracted working copy | In | Run the review and store its fixtures and output |
| Synthetic account inventory | In | Represents an export from the fictional WORS identity store |
| Python and optional PowerShell | In | Evaluate inventory and present review exceptions |
| Output directory and working assessment records | In | Store generated evidence and manual review notes |
| Fictional WORS application and identity store | Scenario only | Supply the business context represented by the CSV |
| GitHub portfolio | External | Holds reviewed source, synthetic fixtures and publication-ready evidence |

The modeled flow is fictional identity export → local CSV → review script → findings CSV → analyst triage → POA&M → retest. The runnable lab starts at the local CSV. The scripts require neither network access nor directory credentials.

## Roles and decisions

| Fictional role | Responsibility |
|---|---|
| System Owner | Own scope and remediation decisions |
| Identity Operations Lead | Own accounts, approvals, inactivity reviews and corrective action |
| GRC Analyst | Maintain the matrix, collect evidence and draft the POA&M |
| Assessor | Review procedures, evidence and closure criteria |
| Authorizing Official role | Review residual risk in a later tabletop exercise |

For categorization practice, document a **provisional Low/Moderate/Low** confidentiality, integrity and availability impact profile for the *modeled system*. The assumptions are fictional business records, status errors that could materially affect mission reporting, and short outages manageable with a manual workaround. The modeled overall impact is Moderate under the high-water-mark approach. Revisit those assumptions during the Categorize step. The 20 controls are a curated learning selection. A full baseline selection, tailoring and approval decision is future work.

## Account management policy for the exercise

The Identity Operations Lead reviews enabled accounts monthly and checks for documented approval. For enabled human accounts, 30 or more calendar days since the last sign-in triggers review. Missing human sign-in dates require reconciliation with account creation and authoritative activity records. An approved enabled service account requires manual review of its owner, purpose and activity evidence. Disabled accounts are recorded and skipped for these sample checks. The script neither modifies accounts nor grants access.

These are fictional organization-defined rules for the exercise. Further areas of AC-2 include account lifecycle actions, periodic review and notification procedures.
