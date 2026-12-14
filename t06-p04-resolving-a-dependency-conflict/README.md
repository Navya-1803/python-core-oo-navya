# Resolving a Dependency Conflict

## Objective

Reproduce and resolve a dependency conflict between two local SDK packages.

## Initial Requirements

- legacy-sdk 1.0.0 requires urllib3<2
- modern-sdk 1.0.0 requires urllib3>=2

These requirements are incompatible.

## Reproducing the Conflict

Install the legacy SDK:

```powershell
uv pip install ./legacy-sdk --python .venv\Scripts\python.exe