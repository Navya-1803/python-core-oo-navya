# Problem 2.5 - Card Fraud Velocity Detector

## Problem Statement

A payments company detects suspicious card activity using two rules:

1. More than 3 transactions within 60 seconds.
2. 3 or more distinct devices within 10 minutes.

Process transactions in timestamp order and emit the first transaction
that breaks each rule for each card.

## Concepts Used

- Dictionaries
- Sets
- Collections
- deque
- defaultdict
- Sliding windows
- Set comprehensions
- Tuple unpacking
- Time-based event processing

## Project Structure

src/fraud_detector/
- __init__.py
- detector.py

## Setup

```powershell
uv pip install -r requirements-dev.txt
uv pip install -e .