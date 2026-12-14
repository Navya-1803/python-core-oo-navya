# Supply-Chain Security Audit and Hash-Locked Install

## Objective

Audit Python dependencies for known vulnerabilities, upgrade vulnerable
packages, generate a hash-pinned requirements file, and install packages
using hash verification.

## Project Structure

```text
t06-p05-supply-chain-security-audit-and-hash-locked-install/
│
├── requirements.in
├── requirements.lock
├── README.md
└── .github/
    └── workflows/
        └── security-audit.yml