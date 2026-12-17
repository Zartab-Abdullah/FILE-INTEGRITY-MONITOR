
# File Integrity Monitor (FIM)

A Python-based File Integrity Monitoring tool that detects unauthorized file changes using SHA-256 hashing.

## Features

- SHA-256 file hashing
- File creation detection
- File modification detection
- File deletion detection
- Baseline creation and comparison
- Security event logging
- Automated JSON reports
- Tkinter GUI dashboard

## Tech Stack

- Python
- Tkinter
- SHA-256
- JSON
- Logging

## How It Works

1. Select a folder to monitor.
2. Create a baseline of its files.
3. Scan the folder again.
4. Compare current file hashes against the baseline.
5. Identify new, modified, deleted, and unchanged files.

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL](https://github.com/Zartab-Abdullah/FILE-INTEGRITY-MONITOR
cd FILE-INTEGRITY-MONITOR
```

Run the application:

```bash
python main.py
```

## Project Structure

```text
FILE-INTEGRITY-MONITOR/
├── main.py
├── gui.py
├── scanner.py
├── integrity.py
├── logger.py
├── requirements.txt
└── README.md
```

## Purpose

Developed as a cybersecurity learning project to explore file integrity monitoring, cryptographic hashing, and security event detection.

## Screenshots

![Dashboard](image.png)

![Scan Results](image.png)
