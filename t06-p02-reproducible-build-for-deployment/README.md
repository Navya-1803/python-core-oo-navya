# T06-P02: Reproducible Build for Deployment

## Problem Statement

An application works on a developer's laptop but fails on the deployment
server because package versions differ.

Freeze exact dependency versions into requirements.txt, create a new
virtual environment, install dependencies from the file, and verify
that both environments are identical.

## Concepts Used

- Virtual environments
- Dependency freezing
- requirements.txt
- Version pinning
- Environment reproduction
- Dependency installation
- Package comparison

## Project Structure

```text
t06-p02-reproducible-build-for-deployment/
├── README.md
├── app.py
├── requirements.txt
├── original-packages.txt
├── deployment-packages.txt
├── .venv/
└── .venv2/