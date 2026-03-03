# Mail Threat Analyzer

A simple CLI-based email threat analyzer written in Python.

This project was built as part of my cybersecurity learning journey.  
It focuses on detecting basic phishing indicators using heuristic rules.

It is not meant to be a production-ready security tool
it's a foundation that will grow over time.

---

## Features

- Reads email content from a file
- Extracts URLs
- Detects email addresses
- Identifies IP addresses
- Scans for suspicious keywords
- Calculates a basic risk score

---

## Usage

```bash
python mail_threat_analyzer.py --file mailcheck/high_1.txt