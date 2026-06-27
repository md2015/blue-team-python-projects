# Training Incident Report

Generated: 2026-06-27 03:07

## Executive summary

Summarize the validated facts, impact, and current status.

## Scope

List affected users, hosts, services, and time window.

## Timeline

| timestamp | source_file | summary | context |
| --- | --- | --- | --- |
| Jun 25 09:14:01 | log_findings.csv | 1 / Jun 25 09:14:01 / 203.0.113.77 / invalid / failed password; invalid user | Jun 25 09:14:01 web01 sshd[1011]: Failed password for invalid user admin from 20 |
| Jun 25 09:14:08 | log_findings.csv | 2 / Jun 25 09:14:08 / 203.0.113.77 / root / failed password; root | Jun 25 09:14:08 web01 sshd[1018]: Failed password for root from 203.0.113.77 por |
| Jun 25 09:14:13 | log_findings.csv | 3 / Jun 25 09:14:13 / 203.0.113.77 / devops / failed password | Jun 25 09:14:13 web01 sshd[1021]: Failed password for devops from 203.0.113.77 p |
| Jun 25 09:15:02 | log_findings.csv | 4 / Jun 25 09:15:02 / user / sudo; root | Jun 25 09:15:02 web01 sudo: pam_unix(sudo:session): session opened for user root |
| Jun 25 09:18:22 | log_findings.csv | 5 / Jun 25 09:18:22 / 192.0.2.15 / backup / failed password | Jun 25 09:18:22 web01 sshd[1102]: Failed password for backup from 192.0.2.15 por |
| 2026-06-25 09:11:00 | windows_triage.csv | 2026-06-25 09:11:00 / WIN-CLIENT01 / 4625 / Failed logon / Medium | An account failed to log on |
| 2026-06-25 09:13:00 | windows_triage.csv | 2026-06-25 09:13:00 / WIN-CLIENT01 / 4672 / Special privileges assigned / High | Special privileges assigned to new logon |
| 2026-06-25 09:20:00 | windows_triage.csv | 2026-06-25 09:20:00 / WIN-CLIENT01 / 1102 / Audit log cleared / High | The audit log was cleared |
|  | baseline.csv | assets.csv / 190 / bb3a2e2c97edd268817701e09e2c5fc6d88fa99e0356aa8f1704a5b970bab |  |
|  | baseline.csv | case_study/auth.log / 489 / 270aa19c1b944baf84f55edc7fd62b02440924b3d6082efef7c6 |  |
|  | baseline.csv | case_study/iocs.csv / 130 / 45bdc5de5cd0246e25342ca38e90444ea6b44e7a60e8b579ac87 |  |
|  | baseline.csv | case_study/proxy.log / 324 / 0227b3d80e80576c4870a2e39e8bf7de01403aff080c54831c5 |  |


## Findings

### failed_login_findings.csv

| source_ip | failed_count | unique_users | verdict | reason |
| --- | --- | --- | --- | --- |
| 203.0.113.77 | 3 | 3 | Alert | Repeated failed logins |
| 192.0.2.15 | 1 | 1 | Watch | Below threshold |


## Containment actions

Record actions, approvals, and times.

## Lessons learned

Record what detection worked and what should improve.