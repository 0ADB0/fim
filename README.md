# PyFIM (Python File Integrity Monitor) 🛡️

**PyFIM** is a lightweight File Integrity Monitoring tool written in Python. It detects unauthorized changes in files within a specified directory by comparing SHA-256 hashes against a pre-recorded baseline. It acts as a basic Intrusion Detection System (IDS) for the file system.

## 📌 Features

- **SHA-256 Hashing:** Uses secure hashing algorithms to verify file content.
- **Real-Time Monitoring:** Continuously scans for changes.
- **Event Detection:** Identifies three types of file system events:
  - `[!] NEW FILE DETECTED`
  - `[⚠] FILE MODIFIED` (Content changed)
  - `[X] FILE DELETED`
- **Portable:** Runs with standard Python libraries (no external pip install required).

## 🚀 Usage

The tool operates in two modes: **Initialization** and **Monitoring**.

### 1. Initialization Mode (`init`)
First, you must create a "baseline". This calculates hashes of all existing files in the target directory and saves them to `baseline.txt`.

```bash
python fim.py -m init -d ./target_folder
-m init: Sets the mode to initialization.

-d <path>: Specifies the directory to be indexed.

2. Monitoring Mode (monitor)
After the baseline is created, run the tool in monitoring mode to detect changes.

Bash

python fim.py -m monitor -d ./target_folder
The script will loop infinitely, checking the files every second.

Alerts will be printed to the console immediately upon detection.

Note: The baseline.txt file must exist in the same directory as the script for this mode to work.

⚠️ Disclaimer
This tool is designed for educational purposes and basic server monitoring. It is not a replacement for enterprise-grade security solutions like OSSEC or Tripwire.