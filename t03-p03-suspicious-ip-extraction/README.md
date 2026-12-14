# T03-P03: Suspicious IP Extraction from Server Logs

## Problem Statement

A security analyst wants to identify unique IP addresses that generated server
errors (HTTP status 500 and above) and count how many errors each IP caused.

Parse log lines and use set and dictionary comprehensions.

## Concepts Used

- String splitting
- List comprehension
- Set comprehension
- Dictionary comprehension
- Filtering records
- Counting occurrences

## Project Structure

```text
t03-p03-suspicious-ip-extraction/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── suspicious_ip/
        ├── __init__.py
        └── extraction.py