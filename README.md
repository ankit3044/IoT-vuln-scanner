# IoT Security Threat Detection & Vulnerability Scanner

A lightweight, educational tool to scan IoT/edge devices for common security issues:
- Open ports & basic service fingerprinting
- Weak/default credentials (dictionary-based checks for HTTP Basic Auth)
- Optional Shodan exposure check (if SHODAN_API_KEY is set)
- HTML report + Flask dashboard

> **Note**: This project is designed for learning and lawful testing on devices you own or have explicit permission to test. Do not use it on networks/devices without authorization.

## Features
- Fast TCP port scan on common IoT ports (22,23,80,443,554,8080,8883,1883,5353,49152).
- HTTP Basic Auth default-credential check against `/` or a user-specified path.
- Optional Shodan lookup (skips gracefully if no API key).
- CLI runner + Web dashboard with results.
- Generates a self-contained HTML report (`reports/scan-*.html`).

## Tech Stack
- Python 3.9+
- Flask (web UI)
- Requests (HTTP checks)
- Jinja2 (templates)
- (Optional) Shodan

## Quick Start (CLI)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run a quick scan on a target
python scripts/run_scan.py --target 192.168.1.10 --out reports

# With basic default-cred check on HTTP
python scripts/run_scan.py --target 192.168.1.10 --http-path / --check-default-creds
```

## Quick Start (Web Dashboard)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Start the Flask app
python web/app.py
# Open http://127.0.0.1:5000
```

## Legal & Ethical Use
- Only scan devices you **own** or have **explicit written permission** to test.
- The authors and contributors are **not responsible** for misuse.

## Project Structure
```
app/
  scanner.py              # port scan + fingerprints
  firmware_checker.py     # version parsing helpers (demo)
  shodan_module.py        # optional Shodan exposure
  report/report_generator.py
web/
  app.py                  # Flask dashboard
  templates/
    index.html
    results.html
scripts/
  run_scan.py             # CLI entry point
data/
  default_creds.json      # dictionary of vendor: [(user,pass)]
tests/
  test_scanner_smoke.py
requirements.txt
```

## Example CV/SOP Line
- Built a Python-based IoT vulnerability scanner with port-fingerprinting, default-credential detection, and optional Shodan exposure checks; delivered CLI + Flask dashboard and HTML reporting.
