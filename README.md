# Mail Threat Analyzer

A simple CLI-based email threat analyzer written in Python.  
It focuses on detecting basic phishing indicators using heuristic rules.

It is not meant to be a production-ready security tool
it's a foundation that will grow over time. ദ്ദി◝ ⩊ ◜.ᐟ

---

## Features

- Reads email content from a file (mailcheck file)
- Extracts URLs
- Detects email addresses
- Identifies IP addresses
- Scans for suspicious keywords
- Calculates a simple risk score

---

## Usage

```bash
python mail_threat_analyzer.py --file mailcheck/any.txt
