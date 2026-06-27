# Blue Team Python Projects Companion Repository

This repository contains the code and safe sample data for the book **Blue Team Python Projects**.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run one project

```bash
python tools/log_analyzer.py data/sample_auth.log --output output/log_findings.csv
```

## Safety

Use only logs and files you own or have permission to examine. Do not upload real private logs, secrets, student data, or live malware.
