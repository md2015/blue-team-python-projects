# Case Study Incident Report

Generated: 2026-06-27 03:07

## Executive summary

Summarize the validated facts, impact, and current status.

## Scope

List affected users, hosts, services, and time window.

## Timeline

| timestamp | source_file | summary | context |
| --- | --- | --- | --- |
| 2026-06-25 09:17:01 | log_findings.csv | 1 / 2026-06-25 09:17:01 / 203.0.113.77 | 2026-06-25 09:17:01 web01 203.0.113.77 GET /login 401 user=admin |
| 2026-06-25 09:17:08 | log_findings.csv | 2 / 2026-06-25 09:17:08 / 203.0.113.77 / root | 2026-06-25 09:17:08 web01 203.0.113.77 GET /login 401 user=root |
| 2026-06-25 09:18:30 | log_findings.csv | 3 / 2026-06-25 09:18:30 / 198.51.100.24 | 2026-06-25 09:18:30 web01 198.51.100.24 GET /dashboard 200 user=samira |
|  | failed_login_findings.csv | 203.0.113.77 / 3 / 3 / Alert / Repeated failed logins |  |
|  | failed_login_findings.csv | 192.0.2.15 / 1 / 1 / Watch / Below threshold |  |
|  | ioc_matches.csv | data/case_study/auth.log / 1 / 203.0.113.77 / ip / high | Jun 25 09:14:01 web01 sshd[1011]: Failed password for invalid user admin from 20 |
|  | ioc_matches.csv | data/case_study/auth.log / 2 / 203.0.113.77 / ip / high | Jun 25 09:14:08 web01 sshd[1018]: Failed password for root from 203.0.113.77 por |
|  | ioc_matches.csv | data/case_study/auth.log / 3 / 203.0.113.77 / ip / high | Jun 25 09:14:13 web01 sshd[1021]: Failed password for devops from 203.0.113.77 p |
|  | ioc_matches.csv | data/case_study/iocs.csv / 2 / 203.0.113.77 / ip / high | 203.0.113.77,ip,high |
|  | ioc_matches.csv | data/case_study/iocs.csv / 3 / strange-bonus-verify.xyz / domain / medium | strange-bonus-verify.xyz,domain,medium |
|  | ioc_matches.csv | data/case_study/iocs.csv / 4 / secure-update-login.example.com / domain / medium | secure-update-login.example.com,domain,medium |
|  | ioc_matches.csv | data/case_study/proxy.log / 1 / secure-update-login.example.com / domain / mediu | 2026-06-25 09:17:02 user=samira src=10.10.5.23 url=https://secure-update-login.e |


## Findings

### ioc_matches.csv

| file | line | indicator | type | severity |
| --- | --- | --- | --- | --- |
| data/case_study/auth.log | 1 | 203.0.113.77 | ip | high |
| data/case_study/auth.log | 2 | 203.0.113.77 | ip | high |
| data/case_study/auth.log | 3 | 203.0.113.77 | ip | high |
| data/case_study/iocs.csv | 2 | 203.0.113.77 | ip | high |
| data/case_study/iocs.csv | 3 | strange-bonus-verify.xyz | domain | medium |
| data/case_study/iocs.csv | 4 | secure-update-login.example.com | domain | medium |
| data/case_study/proxy.log | 1 | secure-update-login.example.com | domain | medium |
| data/case_study/proxy.log | 3 | strange-bonus-verify.xyz | domain | medium |


## Containment actions

Record actions, approvals, and times.

## Lessons learned

Record what detection worked and what should improve.