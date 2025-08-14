# Password Audit Tool

## Overview
This Python project is a **password auditing tool** designed to analyze password hashes and generate detailed reports.  
It attempts to crack hashes using a provided wordlist and produces a professional report in both Markdown (`report.md`) and plain text (`report.txt`) formats.  

**Purpose:** Educational and ethical password auditing only. Do **not** use on real systems without permission.

---

## Features
- Supports multiple hash algorithms:
  - MD5
  - SHA-1
  - SHA-224
  - SHA-256
  - SHA-384
  - SHA-512
- Reads hashes from `hashes.txt` and passwords from `wordlist.txt`
- Generates:
  - `report.md` with tables and professional formatting
  - `report.txt` plain-text version
- Automatically creates a `reports/` folder for saving outputs
- Calculates statistics like total hashes, cracked hashes, and success rate

---

## Requirements
- Python 3.8+  
- Standard Python libraries: `hashlib`, `datetime`, `pathlib`

---
