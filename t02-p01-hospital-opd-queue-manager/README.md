# Problem 2.1 - Hospital OPD Queue Manager

## Problem Statement

Manage a hospital outpatient department queue using a Python list.

Supported operations:
- register: Add a patient at the end.
- emergency: Add an emergency patient at the front.
- cancel: Remove a patient from the queue.
- next: Serve the first patient.

## Concepts Used

- Python Lists
- append()
- insert()
- remove()
- pop()
- Queue operations
- Type aliases
- Type hints

## Project Structure

src/opd_queue/
- __init__.py
- queue_manager.py

## Setup

```powershell
uv pip install -r requirements-dev.txt
uv pip install -e .