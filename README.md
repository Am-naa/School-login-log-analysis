# Bright Future School Sample Login Log

## Purpose
This repository contains a fictional `auth.log` sample and an investigation of login activity for the Task 1 exercise.

## Data note
All log entries and IP addresses are generated sample data. They do not represent real people, accounts, or school systems.

## Files
- `auth.log` — generated sample login records.
- `investigation.md` — PowerShell commands, their outputs, and plain-English findings.

## How to reproduce
Open PowerShell in the folder containing `auth.log`, then run the commands shown in `investigation.md`. The commands search the sample log for failed and successful password logins and summarize the matching IP addresses.

## Main findings
- Repeated failed attempts: **[198.51.100.23]**, **[10]** attempts.
- Unusual successful login: **[203.0.113.77]**, shown in this log line: **[Dec 24 09:30:00 school-server sshd[6288]: Accepted password for admin from 203.0.113.77 port 50100 ssh2]**.

These are findings from the sample data only; they do not establish that a real system was accessed.

### Running and Testing

## Run the log checker

Run these commands in PowerShell from the project folder:

```powershell
uv run python .\log-checker.py .\auth.log
uv run python .\log-checker.py .\clean.log

### Error handling test

To check that the script reports an empty log file clearly, run:

```powershell
uv run python .\log-checker.py .\empty.log

Expected output:
Error: log file is empty: empty.log

## Check the missing-file error:

uv run python log-checker.py missing.log

Error: log file not found: missing.log


### Sample asset risks

This is a fictional sample setup for Bright Future School, not a description of a real school.
See the [asset and risk register](asset-risk-register.md).
