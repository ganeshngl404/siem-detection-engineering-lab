# SIEM Detection Engineering Lab

Production-style detection engineering project for a junior SOC analyst portfolio. It converts security scenarios into alert logic, test data, analyst runbooks, and measurable tuning notes.

## Why This Repo Matters

Hiring managers want to see more than tools. This repo shows that I can:

- Turn suspicious behavior into SIEM detections.
- Write clear detection logic and analyst response steps.
- Reduce false positives with tuning notes.
- Document severity, data requirements, and escalation criteria.

## Detection Coverage

| Detection | Data Source | Severity | Goal |
| --- | --- | --- | --- |
| Brute Force Login Spike | Auth logs | Medium | Detect repeated failed login attempts |
| Suspicious Web Path Probe | Apache logs | Medium | Catch web reconnaissance |
| PowerShell Download Cradle | Windows Event Logs | High | Identify suspicious script execution |
| New Local Admin Created | Windows Security | High | Detect privilege persistence |
| DNS Beacon Pattern | DNS logs | Medium | Hunt periodic outbound callbacks |

## Repository Map

| Path | Purpose |
| --- | --- |
| `detections/detection-catalog.yml` | Detection catalog with severity, logic, and response |
| `tools/detection_validator.py` | Lightweight YAML validation script |
| `reports/detection-engineering-report.md` | Final portfolio report |
| `playbooks/alert-triage-runbook.md` | SOC triage workflow |

## Run Validation

```bash
python tools/detection_validator.py detections/detection-catalog.yml
```

## Skills Highlighted

`Detection engineering` · `SIEM` · `SOC triage` · `False-positive tuning` · `YAML` · `Python`

