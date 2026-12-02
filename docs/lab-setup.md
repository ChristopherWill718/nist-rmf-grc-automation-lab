# Lab setup and GitHub publishing

## 1. Set up the local workspace

1. Extract the ZIP and open a terminal in `nist-rmf-grc-automation-lab`. Confirm that `README.md`, `automation/` and `data/` are visible using `ls` or `Get-ChildItem`.
2. Confirm Python 3.10 or later with `python3 --version` on macOS/Linux or `py -3 --version` on Windows. The Python script uses only the standard library. For the optional PowerShell path, use PowerShell 7 and confirm with `pwsh --version`.
3. Keep the first exercise local. No VMs, Active Directory, administrator access, API keys, or extra packages are required.

## 2. Run the account review

On macOS or Linux:

```bash
python3 automation/account_audit.py
```

On Windows with the Python launcher:

```powershell
py -3 automation/account_audit.py
```

For the PowerShell entry point on macOS or Linux:

```bash
pwsh -NoProfile -File automation/Invoke-AccountAudit.ps1 -PythonCommand python3
```

From Windows PowerShell 7, with `python` available on PATH:

```powershell
./automation/Invoke-AccountAudit.ps1 -PythonCommand python
```

For Windows environments where the Python launcher is the available command, use `-PythonCommand py` after confirming it selects Python 3.10+. PowerShell displays flagged and manual-review rows and writes a separate report. Open `outputs/ac2-findings.csv` for Python or `outputs/ac2-findings-powershell.csv` for PowerShell. If a script is blocked by local policy, use the direct Python command.

Expected summary for the default fixture is **8 accounts, 3 flagged, 2 requiring manual review, 2 clear, and 1 skipped**. If the program rejects a custom CSV, check the header, ID format, dates, and literal lowercase boolean values. A successful run exits zero even when checks flag issues. A failed invocation exits nonzero. Previous output may remain after a failed run, so use a distinct output path for each assessment run.

## 3. Publish the source when ready

Create an empty GitHub repository named `nist-rmf-grc-automation-lab` and start with private visibility while you review the files. Skip initializing the remote with a README, license, or gitignore when using the commands below. In the extracted repository:

```bash
git init -b main
git status --short
git add .gitignore README.md automation controls data docs evidence templates
git diff --cached --stat
git diff --cached
git commit -m "Add NIST RMF and GRC automation starter lab"
git remote add origin https://github.com/YOUR-USERNAME/nist-rmf-grc-automation-lab.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and authenticate using your normal GitHub workflow. If Git requests your author identity, set your desired name and email locally, then repeat the commit. Review the committed files and choose the visibility you want for your portfolio. Add a license if you want to grant reuse rights, and use GitHub's no-reply email if you prefer to keep your personal email private. See [GitHub's guide to adding locally hosted code](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).

## Optional next lab

When you reach the Implement step in the roadmap, add a disposable local VM with fictional identities. Track any boundary change in the SSP. Use built-in lab administration and read-only observation to gather evidence on your own VM. Keep the CSV exercise useful as a repeatable, platform-independent demonstration.
